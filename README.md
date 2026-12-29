# ai-chat-server

A FastAPI backend that lets users chat with a large language model through a [LangGraph](https://langchain-ai.github.io/langgraph/) agent, keeping a separate conversation history for each session.

> **Status:** under active development. Expect breaking changes. This project has no authentication and is intended for local use.

## Features

- Multi-turn conversations, identified by a session ID
- OpenAI and Google AI model factories
- Standard JSON endpoint and Server-Sent Events (SSE) endpoint
- Tracing with [Langfuse](https://langfuse.com/)

## How it works

```mermaid
flowchart LR
    Client -->|POST /message| API[FastAPI]
    API --> Agent[LangGraph agent]
    Agent --> LLM[Language model]
    Agent <--> Memory[(In-memory checkpointer)]
    Agent -.->|traces| Langfuse
```

Each `conv_session_id` maps to a LangGraph thread. History is stored with `InMemorySaver`, so **all conversations are lost when the server restarts**.

## Requirements

- [uv](https://docs.astral.sh/uv/getting-started/installation/)
- Python 3.14 (uv can install it for you)
- An API key for your model provider
- A Langfuse instance (cloud or self-hosted) and its API keys

Developed on macOS.

## Getting started

```bash
git clone https://github.com/PedroPVega/ai-chat-server.git
cd ai-chat-server
uv sync
cp .env.example .env
```

Edit `.env` with your values, then start the server:

```bash
uv run uvicorn src.main:app --port 8080
```

Interactive API docs are available at <http://localhost:8080/docs>.

## Configuration

| Variable | Description |
| --- | --- |
| `LM_URL` | Base URL of the model API |
| `LM_NAME` | Model name |
| `LM_API_KEY` | API key for the model provider |
| `LM_REASONING` | Reasoning toggle (`true` or `false`) |
| `LANGFUSE_SECRET_KEY` | Langfuse secret key |
| `LANGFUSE_PUBLIC_KEY` | Langfuse public key |
| `LANGFUSE_BASE_URL` | Langfuse server URL |

### Switching provider

The OpenAI factory is used by default. To use Google AI, change these lines in `src/agent/graph.py`:

```python
# lang_model: ChatOpenAI = create_lm()
lang_model: ChatGoogleGenerativeAI = create_google_lm()
```

## API

### `POST /message`

```bash
curl -X POST http://localhost:8080/message \
  -H "Content-Type: application/json" \
  -d '{"user_id": "user-1", "conv_session_id": "session-1", "message": "Hello!"}'
```

Response type:

```json
{
  "user_id": "user-1",
  "conv_session_id": "session-1",
  "ai_message": "Hi! How can I help?",
  "error": null
}
```

Reuse the same `conv_session_id` to continue a conversation.

If the model call fails, the endpoint still returns a normal response, with a fallback `ai_message` and the failure details in `error`.

### `POST /message/2` (SSE)

Takes the same request and response bodies.

```bash
curl -N -X POST http://localhost:8080/message/2 \
  -H "Content-Type: application/json" \
  -d '{"user_id": "user-1", "conv_session_id": "session-1", "message": "Hello!"}'
```

This endpoint does **not** stream tokens. It sends keep-alive pings while the model is working, then the full response in a single `stop` event.

Other routes are listed in the [interactive docs](http://localhost:8080/docs).

## Project structure

```text
src/
├── main.py      # FastAPI app and router registration
├── agent/       # LangGraph graph and agent setup
├── api/         # API routers
├── config/      # Application configuration
└── schemas/     # BaseAgent, state, model factory, request and response classes
```

## Known limitations

### App
- No authentication: anyone who can reach the server can use your model key, and can continue any conversation whose session ID they know.
- History is held in memory, so it is not shared between multiple workers and grows until restart.
- Model error messages are returned to the client as is.
- No token streaming.
- No Docker setup yet.
- No exception handling if LangFuse is not setup.

### Agent
- No tools implemented

## License

Released under the [MIT License](LICENSE).