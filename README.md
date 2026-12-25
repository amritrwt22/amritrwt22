# Amrit Singh Rawat

**Software Engineer · DTU '26 · Ex-NVIDIA Intern**

I build LLM-powered developer tools — terminal interfaces, codebase intelligence, and the engineering around them: context budgets, citations, rate limits, fallbacks.

Previously a Software Engineering Intern at **NVIDIA** (compilers/graphics, Bengaluru, Jan–Jul 2026) and a full-stack developer at **NMTronics** (Next.js CMS, Jun–Jul 2025). B.Tech IT from Delhi Technological University, AI/ML minor. LeetCode rating **1798**, 1500+ problems solved.

Open to SDE roles in Bengaluru, Gurugram, Noida, Pune, Delhi, or remote.

**Contact:** [amritrwt22@gmail.com](mailto:amritrwt22@gmail.com)

## Projects

**[ThreadLine](https://github.com/amritrwt22/ThreadLine)** — Claude-style terminal chat app with persistent, context-aware conversations.
Borderless keyboard-first TUI, conversation summarization and token budgeting for long chats, transport-independent services (CLI today, HTTP API tomorrow).
`Python · Textual · FastAPI · PostgreSQL · LangChain · Gemini`

**[RepoLens](https://github.com/amritrwt22/RepoLens)** — Ask a codebase a question, get an answer cited to exact file paths and line numbers.
Indexes any GitHub repo into pgvector; citations are read from the database, never written by the model, so they can't point at files that don't exist. Says "not in this repo" instead of hallucinating.
`Python · FastAPI · pgvector · Gemini · RAG`

**[Issue Navigator](https://github.com/amritrwt22/Issue-Navigator)** — Paste a GitHub issue, get the files to change, cited to exact lines, and how similar bugs were fixed before.
Hybrid semantic + identifier + past-issue search with rank fusion. Scored, not demoed: replays solved issues with the real fix hidden and measures file-localization accuracy.
`Python · LangChain · pgvector · GitHub GraphQL · Gemini`

**[nooa-swarm](https://github.com/amritrwt22/nooa-swarm)** — Generic multi-agent swarm on NVIDIA NOOA.
An orchestrator spawns Researcher, Writer and Critic specialists — each one Python class with tools bundled as methods — and returns a critic-checked report. Local-first, BYOK, mock mode needs no key.
`Python · NOOA · Gemini`

**[WorkWave](https://github.com/amritrwt22/WorkWave-main)** — MERN booking platform for local businesses. JWT auth, real-time chat, [live demo](https://work-wave-five.vercel.app/).
`React · Node.js · Express · MongoDB · Socket.io`

## Currently

- Shipping ThreadLine Docker-first: runnable in 2–3 commands, BYOK
- Building a remote MCP server for RepoLens, so Claude, Cursor and ThreadLine can query indexed codebases as a tool
- Learning in order: LLMs → tools/MCP → agents

## Stack

**Core:** Python · TypeScript · FastAPI · Next.js · PostgreSQL
**AI/LLM:** RAG pipelines · embeddings · pgvector · LangChain · Gemini · context engineering
**Also:** Docker · React · Node.js · MongoDB · REST/SSE · Git
