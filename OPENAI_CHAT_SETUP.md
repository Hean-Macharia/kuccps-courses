# OpenAI course overviews

The chat assistant uses the OpenAI Responses API for short general descriptions of academic fields and catalogue-listed programmes. Programme availability and published entry requirements continue to come from Courses Checker records.

## Render configuration

In the `kuccps-courses` web service environment, set:

- `OPENAI_API_KEY` to an OpenAI API key stored as a secret.
- `OPENAI_MODEL` to `gpt-5.4-mini` (optional, this is the code default).

Save the environment changes and deploy the commit containing this integration. ChatGPT subscriptions and API billing are separate. Confirm that API billing and model access are enabled for the OpenAI account.

## What the integration sends

The model receives a recognized academic topic or a course title returned by the public catalogue. It does not receive the student's full question, grades, identity, payment information, or conversation history. Requests use `store: false`, short timeouts, a small response limit, a process cache, concurrency protection, and a per-worker hourly request cap. If the provider is unavailable, catalogue answers continue to work and general overviews can be omitted.

Model output is presented as a general description. It must not supply admission rules, subject grades, fees, placement promises, or institution-specific facts. Those answers remain grounded in Courses Checker records. Model output is screened before display, though generated text can still be incomplete or mistaken.

`store: false` disables response storage for this request, but it does not by itself promise zero retention in every OpenAI service or abuse-monitoring context. Review OpenAI's current [API data controls](https://developers.openai.com/api/docs/guides/your-data) for the account's applicable settings.

## Checking the live integration

After deployment, open the Course Assistant and ask for a general course overview, then ask for a course's exact published subject requirements. The first should show a general overview and a clear label. The second should show catalogue information. If the overview is absent, inspect Render logs for a provider HTTP status without logging or sharing the API key. A `401` usually indicates a key or account problem, while `429` indicates a rate or billing limit.

The integration has not been tested against a live API key from this workspace.
