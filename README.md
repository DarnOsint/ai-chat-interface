# ai-chat-interface

## 💖 Support This Project — Donations Keep It Free!

If you find this project useful, please consider supporting its development. Your donations help keep it free and actively maintained.

**BTC:** `bc1pzwa89e05x3ym25729tdduc0t77ktpe2xf24mwlw6ryamx3dz6v9q478eul`

**SOL:** `DScse4Skd1JpW3sc7RrdMeJdZVkUpXw6X98B28Uv9Gmp`

---

A universal chat interface SDK for building AI chat applications — supports streaming, multi-turn, and tool use display.

## Features

- **Multi-turn conversations** — Manage complex dialogue flows with full session history.
- **Streaming responses** — Display AI responses in real time as tokens arrive.
- **Tool use display** — Render tool calls and results inline within conversations.
- **Flexible rendering** — Output as plain text, Markdown, code blocks, or thinking traces.
- **Session management** — Create, resume, fork, and summarize chat sessions.
- **Persistent storage** — Save and load sessions with search support.
- **Structured messages** — Pydantic-validated messages with roles, tool calls, metadata, and timestamps.

## Installation

```bash
pip install -r requirements.txt
```

## Quick Start

```python
from ai_chat_interface import ChatInterface, ChatSession

session = ChatSession.create("demo")
chat = ChatInterface(session=session)

chat.send_message("Hello, how can you help me?")

for chunk in chat.stream_response("Tell me about Python."):
    print(chunk, end="", flush=True)

print(chat.get_history())
```

## Architecture

| Module | Class | Purpose |
|---|---|---|
| `chat.py` | `ChatInterface` | Core send/stream/history/export interface |
| `message.py` | `Message` | Pydantic model for chat messages |
| `renderer.py` | `MessageRenderer` | Render messages in various formats |
| `session.py` | `ChatSession` | Session lifecycle management |
| `formatter.py` | `OutputFormatter` | Format streams, code, tables, errors |
| `storage.py` | `ChatStorage` | Persist and query sessions |

## Examples

See the `examples/` directory:

- `basic_chat.py` — Simple send/receive conversation loop.
- `streaming_chat.py` — Real-time streaming output with formatting.

## License

MIT License — see [LICENSE](LICENSE) for details.
