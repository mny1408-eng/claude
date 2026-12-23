# Claude on an Echo Dot

A private Alexa skill: "Alexa, open my claude", then talk normally. Alexa turns
speech into text, AWS Lambda sends it to Claude, Alexa reads the answer aloud.
The Echo itself is not modified.

## You need
- Anthropic API key with credit: https://platform.claude.com (billed separately from a claude.ai subscription)
- AWS account: https://console.aws.amazon.com
- Amazon developer account, using **the same Amazon login as the Echo**: https://developer.amazon.com/alexa/console/ask

## Setup
1. **Alexa console:** Create Skill > name `My Claude` > locale **the same as the Echo's
   language** (Alexa app > Devices > your Echo > Language) > Custom model > **Provision your own**
   hosting > Start from scratch. Copy the Skill ID (`amzn1.ask.skill...`).
2. **AWS Lambda:** set the region to **US East (N. Virginia)**. Create function >
   Author from scratch > `alexa-claude`, runtime **Python 3.13**, architecture **x86_64**.
   - Code > Upload from > .zip file > `claude-alexa.zip`
   - Configuration > General: memory **1024 MB**, timeout **10 seconds**
   - Configuration > Environment variables: `ANTHROPIC_API_KEY`, `ALEXA_SKILL_ID`
   - Add trigger > Alexa > paste the Skill ID. Copy the function's ARN.
3. **Alexa console > Build:**
   - Endpoint > AWS Lambda ARN > paste the ARN as Default Region > Save
   - Interaction Model > JSON Editor > paste `interaction-model.json` > Save > Build
4. **Test tab:** set testing to **Development**, type `open my claude`, then a question.
   When that works, say it to the Echo. No need to publish the skill.

## Settings
- `CLAUDE_MODEL` (Lambda environment variable) defaults to `claude-opus-5-6`.
  `claude-haiku-5-5` is cheaper and built for speed.
- Voice style and answer length: `SYSTEM` in `lambda_function.py`.
- Invocation name: `invocationName` in `interaction-model.json`.

## Limits
- Alexa allows about 8 seconds per answer. Longer answers stop at a full sentence; say "continue".
- Memory lasts for one conversation (last 10 exchanges). No live internet, no claude.ai chats or connectors.
- Questions pass through Amazon and Anthropic. Never say patient-identifiable information.
- Set a monthly spend limit in the Anthropic console.

## Develop
`bash build.sh` makes the zip; `PYTHONPATH=build python3 test_lambda.py` runs the tests.
