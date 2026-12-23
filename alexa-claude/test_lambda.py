"""Runs the skill against a local fake Claude API. python3 test_lambda.py"""
import json, os, threading, time, unittest
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

seen, plan = [], {}


class Fake(BaseHTTPRequestHandler):
    def log_message(self, *a): pass

    def do_POST(self):
        seen.append((self.path, dict(self.headers),
                     json.loads(self.rfile.read(int(self.headers["content-length"])))))
        if plan.get("status", 200) != 200:
            body = b'{"type":"error","error":{"type":"x","message":"no"}}'
            self.send_response(plan["status"]); self.send_header("content-type", "application/json")
            self.send_header("content-length", str(len(body))); self.end_headers(); self.wfile.write(body)
            return
        self.send_response(200); self.send_header("content-type", "text/event-stream"); self.end_headers()

        def ev(t, **k):
            self.wfile.write(f"event: {t}\ndata: {json.dumps({'type': t, **k})}\n\n".encode()); self.wfile.flush()
        try:
            ev("message_start", message={"id": "m", "type": "message", "role": "assistant", "model": "x", "content": [],
               "stop_reason": None, "stop_sequence": None, "usage": {"input_tokens": 1, "output_tokens": 1}})
            ev("content_block_start", index=0, content_block={"type": "text", "text": ""})
            for c in plan["chunks"]:
                if isinstance(c, (int, float)): time.sleep(c)
                else: ev("content_block_delta", index=0, delta={"type": "text_delta", "text": c})
            ev("content_block_stop", index=0)
            ev("message_delta", delta={"stop_reason": plan.get("stop", "end_turn"), "stop_sequence": None}, usage={"output_tokens": 5})
            ev("message_stop")
        except (BrokenPipeError, ConnectionResetError): pass


server = ThreadingHTTPServer(("127.0.0.1", 0), Fake)
threading.Thread(target=server.serve_forever, daemon=True).start()
os.environ.update(ANTHROPIC_API_KEY="test", ALEXA_SKILL_ID="skill", NO_PROXY="127.0.0.1",
                  ANTHROPIC_BASE_URL=f"http://127.0.0.1:{server.server_port}")
import lambda_function as lf
lf.DEADLINE_SECONDS = 1.0


def call(intent=None, query=None, history=(), app="skill"):
    req = {"type": "LaunchRequest"} if intent is None else {
        "type": "IntentRequest", "intent": {"name": intent, "slots": {"query": {"name": "query", "value": query}}}}
    return lf.lambda_handler({"context": {"System": {"application": {"applicationId": app}}},
                       "session": {"attributes": {"history": list(history)}}, "request": req}, None)


def said(r): return r["response"]["outputSpeech"]["text"]


class T(unittest.TestCase):
    def setUp(self): plan.clear(); seen.clear()

    def test_launch_listens(self):
        r = call()
        self.assertFalse(r["response"]["shouldEndSession"])
        self.assertEqual(r["response"]["directives"][0]["slotToElicit"], "query")

    def test_wrong_skill_rejected(self):
        with self.assertRaises(PermissionError): call(app="other")

    def test_answer_prefix_and_history(self):
        plan["chunks"] = ["It is **Kuala", " Lumpur**."]
        old = [{"role": "user", "content": "hi"}, {"role": "assistant", "content": "hello"}]
        r = call("WhatIntent", "is the capital of malaysia", old)
        self.assertEqual(said(r), "It is Kuala Lumpur.")
        body = seen[0][2]
        self.assertEqual([m["content"] for m in body["messages"]], ["hi", "hello", "what is the capital of malaysia"])
        self.assertEqual(body["output_config"], {"effort": "low"})
        self.assertEqual(body["fallbacks"], "default")
        self.assertEqual(len(r["sessionAttributes"]["history"]), 4)

    def test_deadline_speaks_full_sentences(self):
        plan["chunks"] = ["First point. Second po", 2, "int."]
        t = time.monotonic(); r = call("ChatIntent", "x")
        self.assertLess(time.monotonic() - t, 1.5)
        self.assertEqual(said(r), "First point. There's more. Say continue to hear it.")

    def test_deadline_with_nothing(self):
        plan["chunks"] = [2, "late"]
        r = call("ChatIntent", "x")
        self.assertIn("too long", said(r)); self.assertEqual(r["sessionAttributes"]["history"], [])

    def test_bad_key(self):
        plan["status"] = 401
        self.assertIn("API key", said(call("ChatIntent", "x")))

    def test_refusal_not_remembered(self):
        plan.update(chunks=["partial"], stop="refusal")
        r = call("ChatIntent", "x")
        self.assertIn("can't help", said(r)); self.assertEqual(r["sessionAttributes"]["history"], [])

    def test_cold_start_shortens_wait(self):
        now = lf.datetime.now(lf.timezone.utc)
        lf.DEADLINE_SECONDS = 6.5
        try:
            self.assertAlmostEqual(lf.time_left((now - lf.timedelta(seconds=3)).isoformat()), 4.2, delta=0.2)
            self.assertEqual(lf.time_left(now.strftime("%Y-%m-%dT%H:%M:%SZ")) <= 6.5, True)
            self.assertEqual(lf.time_left(None), 6.5)
        finally:
            lf.DEADLINE_SECONDS = 1.0

    def test_stop(self): self.assertTrue(call("AMAZON.StopIntent")["response"]["shouldEndSession"])

    def test_model_and_code_agree(self):
        with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "interaction-model.json")) as f:
            m = json.load(f)
        names = {i["name"] for i in m["interactionModel"]["languageModel"]["intents"] if not i["name"].startswith("AMAZON.")}
        self.assertEqual(names, set(lf.PREFIXES))


if __name__ == "__main__": unittest.main()
