# AI course guide setup

The Course Assistant uses recent user and assistant turns to answer follow-up questions. For general course explanations it tries OpenRouter, Gemini, then OpenAI. The results-page Course Information dialog uses the same provider order and can show an exact-match Wikipedia reference when one is available. Local course names, institutions and published entry requirements remain separate and come from the Courses Checker catalogue.

## Render environment

Set these values on the Flask web service, save and deploy the code change:

- `OPENROUTER_API_KEY` to the existing OpenRouter key stored as a secret.
- `GEMINI_API_KEY` to the existing Gemini key stored as a secret.
- `OPENROUTER_FREE_MODELS` is optional. The default order is `google/gemma-4-26b-a4b-it:free`, then `google/gemma-4-31b-it:free`.
- `GEMINI_COURSE_MODEL` is optional and defaults to `gemini-2.5-flash`.
- `OPENAI_API_KEY` is an optional later fallback for course explanations and chat answers.

OpenRouter's free endpoints can be rate limited or unavailable. The configured models are tried in order, followed by Gemini. A free label does not guarantee availability, response time, or permanent free access. The default model list can be changed with `OPENROUTER_FREE_MODELS` without exposing keys in code.

## Model selection

The integration uses text-generation models for explanations. Several other IDs in the supplied list are specialized models and are not suitable for prose answers: Perplexity Decider, ScaleDown Toolcall, LangChain Raven, Respan Span, Ant Digital LingDT Decision, NVIDIA Rerank and NVIDIA Embed return decisions, tool calls, rankings or vectors. They are not included in the chat generation list. The NVIDIA free model listing also describes collection and logging of submitted information, so the default configuration avoids sending user chat text to those models. GLM 5.3 and the coding/agent models are left out of the fast default order because they can add considerable latency. Other text-generating model IDs can be trialled by setting `OPENROUTER_FREE_MODELS` to a comma-separated list.

The result-page overview receives only public course-catalogue information. The model is instructed to explain the field and avoid creating or changing grades, subject requirements, fees, placement claims or accreditation details. The UI labels the generated explanation and continues to show catalogue requirements separately. The chat model may use the current question and up to eight recent user/assistant turns to understand follow-ups. A catalogue miss no longer ends the answer. It can still explain the subject generally while noting that exact current requirements need a catalogue record.

## Verify after deployment

Open a results page and use **Course information**. Check that the dialog shows a generated overview and the catalogue details. In Course Assistant, ask “Tell me about computer science” and then ask for a programme's subject requirements. The first should include an overview. The second should remain grounded in catalogue data.

If an overview is missing, check Render logs for the provider name and HTTP status. Do not print or share API keys. Free models may return HTTP 429; that can affect all free models on the OpenRouter account for a short period. The code then falls back to Gemini.

## Provider notes

OpenRouter models are documented through [OpenRouter's free models directory](https://openrouter.ai/collections/free-models/). Its Perplexity Decider, LangChain Raven, Respan Span, LingDT Decision and ScaleDown Toolcall entries use structured decision or extraction interfaces instead of ordinary text generation. NVIDIA's Nemotron Rerank and Embed entries return ranked results or embeddings. [OpenRouter model pages](https://openrouter.ai/models?supported_parameters=free) list current capabilities and free-tier availability, which can change.

The model descriptions are generated and can be incomplete. Do not treat them as official KUCCPS requirements or admission decisions.
