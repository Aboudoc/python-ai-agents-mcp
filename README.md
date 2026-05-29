# Python AI Agents & MCP

A hands-on Python course for builders who want to go from zero to autonomous AI agents and production-ready MCP servers — using a Web3 security context as a practical playground throughout.

## What you'll build

- CLI security tools (recon, header scanning, directory brute-forcing)
- Web3 vulnerability analyzers
- Autonomous AI agents powered by Claude
- Full MCP servers with sampling, notifications, and HTTP transport

---

## Course structure

### 101 — Python foundations

| Module | Topic | Status |
|--------|-------|--------|
| 1 | **Basics** — variables, lists, dicts, loops, functions | ✅ |
| 2 | **Talking to the real world** — subprocess, HTTP requests, web recon | ✅ |
| 3 | **Directory brute-forcing** — building a real security tool | ✅ |
| 4 | **Web3 security tools** — smart contract analyzers | 🚧 |
| 5 | **Autonomous AI agents** — tool-calling agents with Claude | 🚧 |
| 6 | **The MCP server** — building your first MCP server | 🚧 |

Each module is self-contained with exercises and a challenge at the end.

---

### Advanced MCP

Deep dives into the Model Context Protocol — how it works, how to build with it, and how to run it in production.

#### Core MCP features

| Topic | Description | Status |
|-------|-------------|--------|
| **Sampling** | Let the server call Claude through the client | ✅ |
| Sampling walkthrough | Step-by-step implementation with `FastMCP` | ✅ |
| **Log & progress notifications** | Stream logs and progress from server to client | 🚧 |
| Notifications walkthrough | Live progress bars and structured logs | 🚧 |
| **Roots** | Expose filesystem roots to the server | 🚧 |
| Roots walkthrough | Scoping file access in a real tool | 🚧 |
| Survey | Full feature recap and when to use each | 🚧 |

#### Transports and communication

| Topic | Description | Status |
|-------|-------------|--------|
| **JSON message types** | Requests, responses, notifications — the full spec | 🚧 |
| **The STDIO transport** | Local process communication, how it works under the hood | 🚧 |
| **The StreamableHTTP transport** | Remote MCP over HTTP with streaming | 🚧 |
| StreamableHTTP in depth | SSE, resumability, session management | 🚧 |
| State and StreamableHTTP | Stateful vs stateless servers, session lifecycle | 🚧 |

---

## Stack

- **Python** 3.10+
- **[MCP SDK](https://github.com/modelcontextprotocol/python-sdk)** — `mcp[cli] >= 1.9.3`
- **[Anthropic SDK](https://github.com/anthropics/anthropic-sdk-python)** — `anthropic >= 0.53.0`
- **[uv](https://docs.astral.sh/uv/)** — dependency management

---

## Getting started

```bash
# Clone
git clone https://github.com/Aboudoc/python-ai-agents-mcp.git
cd python-ai-agents-mcp

# Install dependencies (advanced-mcp examples)
cd advanced-mcp/client-server-simple
uv sync

# Set your Anthropic API key
export ANTHROPIC_API_KEY=sk-...

# Run the sampling example
uv run client-simple.py
```

---

## Sampling — quick look

The sampling pattern lets the **MCP server** ask Claude to generate text through the **client**, keeping AI logic decoupled from tool logic.

```
Client ──► Server: call_tool("summarize", {...})
Server ──► Client: create_message(prompt)      ← sampling request
Client ──► Claude: messages.create(...)
Claude ──► Client: response
Client ──► Server: CreateMessageResult
Server ──► Client: tool result
```

See [`advanced-mcp/client-server-simple/`](advanced-mcp/client-server-simple/) for the full working example.

---

## Repository layout

```
.
├── 101-module-1-Basics/                        # Variables, lists, dicts, loops, functions
├── 101-module-2-Python-for-Hackers-.../        # subprocess, web recon, HTTP tools
├── 101-module-3-Directory-brutforcing/         # Brute-force scanner
├── 101-module-4-Building-Web3-Security-Tools/  # (coming soon)
├── 101-module-5-Building-Autonomous-AI-Agents/ # (coming soon)
├── 101-module-6-The-MCP-Server/                # (coming soon)
└── advanced-mcp/
    ├── client-server-simple/                   # Sampling: FastMCP server + async client
    ├── client.py                               # Full MCPClient class with sampling callback
    └── client_simple_robuste.py                # Minimal robust client pattern
```
