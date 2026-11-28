<div align="center">

<img src="assets/banner.svg" alt="Beyond ChatGPT — Build Your First AI Agent" width="100%"/>

### The AI agent that doesn't just talk — it **acts**, with permission.

**Python · Gemini · FastAPI · Human-in-the-loop tool calling · Zero paid tools · Zero frameworks**

[![Live on Vercel](https://img.shields.io/badge/●_LIVE-idc--ai--agent.vercel.app-22c55e?style=for-the-badge&labelColor=04220f)](https://idc-ai-agent.vercel.app)
[![Python](https://img.shields.io/badge/Python-3.11+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org)
[![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com)
[![Google Gemini](https://img.shields.io/badge/Google_Gemini-3.5_Flash-8E75B2?style=for-the-badge&logo=google&logoColor=white)](https://aistudio.google.com)
[![License](https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge)](#license)

**▶ Try it now: [idc-ai-agent.vercel.app](https://idc-ai-agent.vercel.app)** — type *"My app shows a database connection error"* and watch the agent ask permission before it acts.

</div>

---

## 🤔 What is this, really?

A **chatbot** takes text in and gives text out. That's it.

An **agent** can also choose to run a piece of *your* code — a **tool** — look at the result, and then answer. Here is the crucial part people miss:

> **The model does not run the code. Your program does. The model only *decides*.**

This project is that idea, shrunk to something you can read in one sitting: a support agent where the one tool is `create_ticket()`, and where a **human must say yes** before anything real happens. That last part — the human gate — is the responsible-AI heart of the whole workshop.

<div align="center">
<img src="assets/architecture.svg" alt="Animated architecture: how the agent thinks" width="100%"/>
</div>

---

## 🎪 Built live at the event — IDC Community Connect, Pune

<div align="center">
<img src="assets/event-spotlight.svg" alt="Animated event spotlight — Indian Data Club Community Connect Pune: rotating rings around the official logo, the event poster with a shine sweep, and the full event facts" width="100%"/>
<br/>
<sub><b>28 Nov 2026 · 10:00 AM IST · Technogise Photos Ltd — Ojas Mahal Banquet, CP-63 MIDC, Chinchwad, Pune</b><br/>speaker <b>Shreeshailaya Vittal Kalmadi</b> · Senior Software Engineer — Data &amp; Platform Engineering · AI/Automation</sub>
</div>

This project wasn't a tutorial follow-along — **the agent, the human-approval gate, and the live deployment were all built during the hands-on session and shipped before the day ended.** The workshop's core idea is baked into the code: a chatbot talks, an agent acts, and a *human approves*.

<details>
<summary><b>🖼️ Official event artwork — click to expand</b></summary>
<br/>

| Event poster | Community Connect badge |
|---|---|
| <img src="assets/event/idc-event-poster.jpg" width="360" alt="IDC Community Connect Pune — Beyond ChatGPT: Build Your First AI Agent, 28th Nov 2026, Technogise"/> | <img src="assets/event/idc-logo.jpg" width="220" alt="Indian Data Club — Community Connect, Pune"/> |

*Artwork © Indian Data Club / Technogise — included to document where and by whom this project was built.*

</details>

---

## ✨ Features — every one of them, in detail

### 1 · The terminal agent — `agent.py`
<div align="center"><img src="assets/demo-terminal.svg" alt="Animated terminal demo" width="70%"/></div>

The live-coding centerpiece. One file, ~70 lines, no frameworks — the whole agent loop naked and visible.

**What it does, step by step:**
1. Prints a ready banner and keeps a conversation `history` list
2. Sends your message to Gemini with the `create_ticket` tool attached
3. **Automatic function calling is disabled on purpose** — so you can *see* the model's tool request instead of it happening invisibly inside a library
4. If Gemini asks for the tool: the draft ticket is printed, and you get `Create this ticket? (y/n)` — typing anything but `y` cancels it
5. Your code runs `create_ticket(**args)`, saves to disk, and hands the result back to Gemini so it writes a natural confirmation ("Ticket #1 is logged…")

**How to use it:**
```powershell
python agent.py
```
Then try:
- `hello` → plain reply, no ticket (it knows the difference)
- `My application is not working. I am getting a database connection error.` → proposal → `y` → ticket saved
- `quit` or `exit` → leaves

**Why it matters:** every stage of "model decides → human approves → code acts" is printed in the terminal. Perfect for teaching.

---

### 2 · The web app — `app.py` + `static/index.html`
<div align="center"><img src="assets/demo-confirm.svg" alt="Animated web UI demo" width="80%"/></div>

The same agent idea served over HTTP — a polished single-page UI with a chat on the left and a live tickets panel on the right. This is the version that's hosted.

**What it does, step by step:**
1. Your chat history is POSTed to `/api/chat`
2. Gemini answers — a plain reply goes straight into the bubble
3. If Gemini wants a ticket, the backend does **not** save it. It returns a `proposal` payload instead
4. An amber proposal card appears with **Create ticket / Cancel** — nothing is written to disk until you click **Create ticket**
5. The tickets panel re-fetches from `/api/tickets` and shows every saved ticket with priority pills (LOW / MEDIUM / HIGH)

**How to run it locally:**
```powershell
uvicorn app:app --reload
```
Open <http://localhost:8000> — chat on the left, tickets on the right, confirm-click in the middle.

---

### 3 · Gemini tool-calling with a human gate — `llm.py`
The brain, wired for teaching:

| Piece | What it does | Why it's interesting |
|---|---|---|
| `client` + `MODEL` | One shared Gemini client (`gemini-3.5-flash` by default — override with `GEMINI_MODEL`) | CLI and web app behave **identically** because they share this file |
| `SYSTEM_INSTRUCTION` | "friendly IT support… only call the tool when the user reports an *actual* problem" | This is where agent behavior is tuned — change the words, change the judgment |
| `tools=[create_ticket]` | Gemini reads the function **name + docstring** to decide when/how to call it | The docstring *is* the tool's manual — edit it and the agent's accuracy changes |
| `automatic_function_calling(disable=True)` | The library is NOT allowed to auto-run the tool | The single most important line: it keeps the human gate possible |

**How to customize:** edit `SYSTEM_INSTRUCTION` to make the agent stricter or looser, edit the `create_ticket` docstring to teach it new categories. No other code changes needed.

---

### 4 · The one tool — `tools.py`
`create_ticket(title, description, priority)` — deliberately boring, deliberately transparent:

- Validates priority (`low` / `medium` / `high`, falls back to `medium` on junk)
- Assigns auto-incrementing `id`, stamps `created_at`, marks `status: open`
- Writes human-readable JSON to `tickets.json` (override location with `TICKETS_FILE` — the Docker/Vercel deployments set it to a writable path)
- `list_tickets()` powers the side panel
- **No Jira, no Zendesk, nothing paid** — a ticket is just a record, so the whole concept stays inspectable

**How to see it working:** create a ticket in the app, then open `tickets.json` — you'll find the exact dict the agent proposed.

---

### 5 · The REST API — `app.py`
| Method | Route | Purpose |
|---|---|---|
| `POST` | `/api/chat` | One agent turn. Returns `{"type":"reply"}` or `{"type":"proposal", ...}` — never saves by itself |
| `GET` | `/api/tickets` | Every saved ticket, for the side panel |
| `POST` | `/api/tickets` | **Confirmed** creation — only the browser's confirm-click calls this |
| `GET` | `/` | The single-page UI |

The API shape *is* the lesson: the model can only ever produce a proposal; the endpoint that mutates state is separate and human-triggered.

---

### 6 · Deploy anywhere in one command
| Target | Command | Notes |
|---|---|---|
| **Vercel** ✅ *live* | `vercel deploy --prod` | `api/index.py` + `vercel.json` included; set `GEMINI_API_KEY`, `GEMINI_MODEL`, `TICKETS_FILE=/tmp/tickets.json` |
| **Docker / Dokploy** | `docker compose up --build` | `TICKETS_FILE=/data/tickets.json` persisted in the `tickets-data` volume; healthcheck included |
| **Local** | `uvicorn app:app --reload` | Secrets in `.env`, never committed |

---

## 🚀 Quickstart (2 minutes)

```powershell
git clone https://github.com/siddhant-pardeshi/IDCPUNE26.git
cd IDCPUNE26

python -m venv .venv
.\.venv\Scripts\Activate.ps1        # macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt

copy .env.example .env              # then paste a free key from https://aistudio.google.com/api-keys
python agent.py                     # terminal agent — or —
uvicorn app:app --reload            # web app → http://localhost:8000
```

> ⚠️ `GEMINI_MODEL` defaults to `gemini-3.5-flash`. If your key predates the model retirement you can set `gemini-2.5-flash`, but new keys should use the default.

---

## 🎓 Workshop: 3 hands-on build prompts

Each prompt is a guided feature-build for the live session — copy-paste one into your coding agent:

<details>
<summary><b>Prompt 1 — Auto-categorize tickets</b></summary>

```
Project: a small Python support-ticket agent in this folder. Read llm.py, tools.py, app.py and static/index.html first.

Goal: make the agent sort every ticket into a category automatically.

Do this:
1. In tools.py, add a `category` argument to create_ticket with default "other". Allowed values: "database", "network", "login", "application", "other". Validate it the same way priority is validated (fall back to "other" if the value is unknown). Store it on the ticket.
2. Update the create_ticket docstring so Gemini knows what each category means and must pick one from the list based on the user's message.
3. In app.py, include the category in the proposal returned by /api/chat.
4. In static/index.html, show the category as a small label on the proposal card and on each ticket in the tickets panel.

Constraints:
- Keep it simple: no new libraries, no database, no new frameworks.
- Do not hard-code any API key. Keep secrets in .env.
- Old tickets in tickets.json that have no category should still display, using "other".

Test:
- Run `python agent.py` and type "I get a database connection error". The proposed ticket should show category "database".
- Run `uvicorn app:app --reload` and check the same thing in the browser at http://localhost:8000.
```
</details>

<details>
<summary><b>Prompt 2 — Add a second tool (service status check)</b></summary>

```
Project: a small Python support-ticket agent in this folder. Read llm.py, tools.py, agent.py and app.py first.

Goal: give the agent a second tool so it can answer status questions, not only open tickets.

Do this:
1. In tools.py, add check_service_status(service_name: str) -> dict. Keep a small dictionary of fake statuses, for example {"database": "degraded", "email": "operational", "api": "down"}. Return {"service": ..., "status": ...}, using "unknown" for names not in the dictionary. Write a clear docstring, because Gemini reads it.
2. In llm.py, add the function to the tools list next to create_ticket.
3. Make the callers handle more than one tool. Right now agent.py and app.py assume every function call is create_ticket. Check the call's name first:
   - In agent.py, only ask for confirmation and save when the name is create_ticket. For any other tool, run it and send its result back to Gemini the same way the existing code does.
   - In app.py, only return a "proposal" for create_ticket. For any other tool, run it, send the result back to Gemini in a second generate call, and return that reply.
4. Test with these questions:
   - "Is the database down?" should call check_service_status and not create a ticket.
   - "My app can't reach the database" should propose a ticket.
   If the agent picks the wrong tool, improve the docstrings, not the code.

Constraints:
- Do not hard-code any API key.
- Keep the new function under 15 lines.

Test in the terminal with `python agent.py`, then in the browser with `uvicorn app:app --reload`.
```
</details>

<details>
<summary><b>Prompt 3 — Resolve a ticket</b></summary>

```
Project: a small Python support-ticket agent in this folder. Read tools.py, app.py and static/index.html first.

Goal: let the user mark a ticket as resolved from the tickets panel.

Do this:
1. In tools.py, add resolve_ticket(ticket_id: int) -> dict. Load the tickets with list_tickets(), find the one with that id, set its status to "resolved", save the file, and return the updated ticket. If the id doesn't exist, return {"error": "Ticket not found"}.
2. In app.py, add a PATCH /api/tickets/{ticket_id} endpoint that calls resolve_ticket and returns the result.
3. In static/index.html, add a "Resolve" button to each open ticket. Clicking it calls the PATCH endpoint, then reloads the tickets panel. Resolved tickets should look different, for example with greyed-out text.

Constraints:
- Keep it simple: no new libraries, no database.
- Do not hard-code any API key.
- Do not delete tickets. Only change their status.

Test: create a ticket through the chat, click Resolve, and check that tickets.json now shows "status": "resolved" for that ticket.
```
</details>

---

## 🗂️ Project structure

```
IDCPUNE26/
├── agent.py              # terminal agent loop (CLI demo)
├── app.py                # FastAPI web app (chat + tickets panel + REST API)
├── llm.py                # shared Gemini client, system instruction, tool wiring
├── tools.py              # create_ticket() / list_tickets() → tickets.json
├── static/
│   └── index.html        # single-page UI (all inline — no build step)
├── api/
│   ├── index.py          # Vercel serverless entrypoint
│   └── requirements.txt  # pinned deps for the Vercel Python runtime
├── assets/               # the animated diagrams you see in this README
│   ├── banner.svg
│   ├── architecture.svg
│   ├── demo-terminal.svg
│   ├── demo-confirm.svg
│   ├── event-spotlight.svg   # animated event spotlight (embedded official artwork)
│   └── event/                # official IDC Community Connect poster + logo
├── Dockerfile            # python:3.11-slim + uvicorn on :8000
├── docker-compose.yml    # tickets-data volume + healthcheck
├── vercel.json           # serverless routing
├── .env.example          # GEMINI_API_KEY / GEMINI_MODEL template
└── requirements.txt      # google-genai, python-dotenv, fastapi, uvicorn
```

## 🔐 Secrets — the responsible way
- `.env` is **git-ignored** — real keys never enter the repo
- On Vercel, `GEMINI_API_KEY` is stored as an **encrypted secret**, injected at runtime
- The Docker/Dokploy path reads the key from the host's Environment tab, not the image
- Get your own free key: [Google AI Studio](https://aistudio.google.com/api-keys)

## 🙏 Credits
Built for **[Indian Data Club](https://github.com/Indian-Data-Club) Community Connect, Pune — *"Beyond ChatGPT: Build Your First AI Agent"***, from the original workshop template by [shreeshailaya](https://github.com/shreeshailaya/IDCPUNE26). This fork is the live-deployed, documented edition.

---

<div align="center">

**⭐ Star this repo if the agent-loop clicked for you — it's the best feedback a workshop can get.**

[Live Demo](https://idc-ai-agent.vercel.app) · [Report an issue](https://github.com/siddhant-pardeshi/IDCPUNE26/issues) · [Follow me](https://github.com/siddhant-pardeshi)

</div>
