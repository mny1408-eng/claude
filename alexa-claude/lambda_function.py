"""Alexa custom skill that lets an Echo talk to Claude. Runs on AWS Lambda.

Alexa gives a skill about 8 seconds to answer. The reply is streamed in a worker
thread; if the deadline hits first, the complete sentences received so far are
spoken and the user can say "continue".
"""
import logging
import os
import re
import threading
import time
from datetime import datetime, timedelta, timezone

import anthropic

log = logging.getLogger()
log.setLevel(logging.INFO)

MODEL = os.environ.get("CLAUDE_MODEL", "claude-opus-5-6")
SKILL_ID = os.environ.get("ALEXA_SKILL_ID", "")
DEADLINE_SECONDS = 6.5
MAX_HISTORY = 20  # messages, i.e. 10 exchanges; Alexa caps the response at 24 KB
MYT = timezone(timedelta(hours=8))

SYSTEM = """You are Claude, speaking through an Amazon Echo smart speaker.
Everything you write is read aloud, so use plain spoken sentences: no markdown, \
lists, emoji, URLs or symbols. Lead with the answer and keep it to about 60 words \
unless the user asks for more detail. The user's words come from speech \
recognition, so silently allow for misheard words, and ask if the meaning is \
really unclear. The voice is English-only: reply in English unless asked for \
another language. You have no internet access here, so say so when a question \
needs live information such as weather, news or prices."""

# AMAZON.SearchQuery drops the sample's carrier words, so put them back.
PREFIXES = {
    "ChatIntent": "",
    "WhatIntent": "what",
    "WhoIntent": "who",
    "WhyIntent": "why",
    "HowIntent": "how",
    "WhenIntent": "when",
    "WhereIntent": "where",
    "TellIntent": "tell me",
    "ExplainIntent": "explain",
}

client = anthropic.Anthropic(timeout=DEADLINE_SECONDS, max_retries=0)


def lambda_handler(event, context):
    app_id = event["context"]["System"]["application"]["applicationId"]
    if not SKILL_ID or app_id != SKILL_ID:
        raise PermissionError("ALEXA_SKILL_ID is unset or does not match the caller")

    request = event["request"]
    history = (event.get("session", {}).get("attributes") or {}).get("history", [])

    if request["type"] == "LaunchRequest":
        return listen("Hi, Claude here. What's on your mind?", history)
    if request["type"] != "IntentRequest":  # SessionEndedRequest and others
        return {"version": "1.0", "response": {}}

    intent = request["intent"]
    name = intent["name"]
    if name in ("AMAZON.StopIntent", "AMAZON.CancelIntent", "AMAZON.NavigateHomeIntent"):
        return goodbye()
    if name == "AMAZON.HelpIntent":
        return listen("Ask me anything, in your own words. Say stop when you're done.", history)

    query = (intent.get("slots", {}).get("query", {}).get("value") or "").strip()
    if name not in PREFIXES or not query:
        return listen("Sorry, I didn't catch that. Say it again?", history)

    question = f"{PREFIXES[name]} {query}".strip()
    answer, ok = ask_claude(history, question, time_left(request.get("timestamp")))
    if ok:
        history = history + [
            {"role": "user", "content": question},
            {"role": "assistant", "content": answer},
        ]
        history = history[-MAX_HISTORY:]
    return listen(answer, history)


def time_left(timestamp):
    """Seconds to wait for Claude, allowing for time a cold start already used."""
    try:
        sent = datetime.fromisoformat(timestamp.replace("Z", "+00:00"))
        used = (datetime.now(timezone.utc) - sent).total_seconds()
    except (AttributeError, TypeError, ValueError):
        return DEADLINE_SECONDS
    return max(2.0, min(DEADLINE_SECONDS, 7.2 - used))


def ask_claude(history, question, seconds):
    """Return (text to speak, whether it is a real answer worth remembering)."""
    chunks, result = [], {}
    expired = threading.Event()
    today = datetime.now(MYT).strftime("%A %d %B %Y")

    params = dict(
        model=MODEL,
        max_tokens=2048,  # includes thinking; the prompt keeps the answer short
        system=f"{SYSTEM}\nToday is {today}.",
        output_config={"effort": "low"},
        messages=history + [{"role": "user", "content": question}],
    )
    if "haiku" not in MODEL:  # Haiku has no server-side refusal fallback
        params.update(betas=["server-side-fallback-2026-07-01"], fallbacks="default")

    def work():
        try:
            with client.beta.messages.stream(**params) as stream:
                for text in stream.text_stream:
                    if expired.is_set():
                        return
                    chunks.append(text)
                result["stop"] = stream.get_final_message().stop_reason
        except Exception as exc:  # handed to the main thread
            result["error"] = exc

    started = time.monotonic()
    worker = threading.Thread(target=work, daemon=True)
    worker.start()
    worker.join(seconds)
    timed_out = worker.is_alive()
    expired.set()
    text = spoken("".join(chunks))
    log.info("model=%s seconds=%.1f stop=%s timed_out=%s",
             MODEL, time.monotonic() - started, result.get("stop"), timed_out)

    error = result.get("error")
    if error is not None:
        log.error("Claude API error: %s: %s", type(error).__name__, error)
        return error_message(error), False
    if result.get("stop") == "refusal":
        return "Sorry, I can't help with that one.", False
    if timed_out or result.get("stop") == "max_tokens":
        partial = complete_sentences(text)
        if partial:
            return partial + " There's more. Say continue to hear it.", True
        return "Sorry, that took too long. Try a shorter question.", False
    if not text:
        return "Sorry, I came up empty. Try asking another way.", False
    return text, True


def error_message(error):
    if isinstance(error, (anthropic.AuthenticationError, anthropic.PermissionDeniedError)):
        return "My API key isn't working. Check the key in Lambda."
    if isinstance(error, anthropic.RateLimitError):
        return "I'm getting too many requests. Give me a minute."
    if isinstance(error, anthropic.BadRequestError):
        return "Claude rejected the request. Check your API credit, then the Lambda log."
    if isinstance(error, anthropic.APITimeoutError):
        return "Sorry, that took too long. Try a shorter question."
    return "Sorry, I couldn't reach Claude. Try again shortly."


def spoken(text):
    text = re.sub(r"[*_`#]+", "", text)
    return re.sub(r"\s+", " ", text).strip()


def complete_sentences(text):
    match = re.match(r".*[.!?](?=\s|$)", text)
    return match.group(0) if match else ""


def listen(text, history):
    """Speak, then keep the mic open. ElicitSlot lets the next turn be free-form."""
    return {
        "version": "1.0",
        "sessionAttributes": {"history": history},
        "response": {
            "outputSpeech": {"type": "PlainText", "text": text[:6000]},
            "reprompt": {"outputSpeech": {"type": "PlainText", "text": "Anything else?"}},
            "directives": [{
                "type": "Dialog.ElicitSlot",
                "slotToElicit": "query",
                "updatedIntent": {
                    "name": "ChatIntent",
                    "confirmationStatus": "NONE",
                    "slots": {"query": {"name": "query", "confirmationStatus": "NONE"}},
                },
            }],
            "shouldEndSession": False,
        },
    }


def goodbye():
    return {
        "version": "1.0",
        "response": {
            "outputSpeech": {"type": "PlainText", "text": "Bye for now."},
            "shouldEndSession": True,
        },
    }
