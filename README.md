<p align="center">
  <img src="assets/header.svg" width="100%" alt="Sreehari R Nair. AI agent systems. A model proposes, CAP permits, the runtime executes, evidence is recorded.">
</p>

I'm Sreehari R Nair (Tommy), a second-year B.Tech CSE (AI) student at MITS, Kochi. I build AI agent systems.

The question I care about: **how do you use an agent without having to trust it?**

My answer so far is to stop relying on the model behaving well. The model proposes. Deterministic code decides what is allowed, and a separate record shows what actually ran.

**Looking for:** a paid, on-site AI / Python internship, June to July 2027, in Kerala or elsewhere in India. [LinkedIn](https://www.linkedin.com/in/sreehari-r-nair/) is the best way to reach me.

---

## Samaktha

A local-first, Windows-first harness for any model, with permissions and memory built into the protocol instead of added on top of a chat UI. Currently v0.5.0 at controlled-pilot stage. [Repository](https://github.com/HARI9037/Samaktha) (public to read, all rights reserved).

![Samaktha last commit](https://img.shields.io/github/last-commit/HARI9037/Samaktha?style=flat&label=Samaktha%20last%20commit&color=0d1117&labelColor=30363d)
![Samaktha commits in the last 30 days](https://img.shields.io/github/commit-activity/m/HARI9037/Samaktha?style=flat&label=commits%20(30%20days)&color=0d1117&labelColor=30363d)

```mermaid
flowchart TD
    A["Request<br/>TUI, CLI or API"] --> B["CAP<br/>policy, approval,<br/>signed permit"]
    B --> C["GAMBIT<br/>plans, cannot execute"]
    C --> D["Router<br/>picks model and provider"]
    D --> E["Runtime<br/>checks the permit, then runs"]
    E --> F["Evidence store<br/>what actually ran"]
```

CAP decides whether an action is allowed and issues a signed permit bound to that exact action. GAMBIT plans but has no way to run anything. The runtime refuses any provider or tool call without a valid permit, and records what happened separately from anything the model says.

<details>
<summary><b>Design rules the code is held to</b></summary>

- Models and planners may propose actions; they cannot execute them.
- Every provider or tool task enters the runtime with a signed permit bound to the exact principal and operation.
- Tool success comes from execution evidence, never from generated text.
- Local-only and privacy constraints survive routing, retries and fallback.
- Memory is scoped by principal, session and workspace.
- Recovery never automatically replays an action whose effect is uncertain.

Source: the repo's [Architecture State](https://github.com/HARI9037/Samaktha/blob/main/docs/ARCHITECTURE_STATE.md) document.

</details>

<details>
<summary><b>Status: working, conditional, roadmap</b></summary>

**Working in the 0.5.0 pilot**

- Permit-checked execution path with per-task validation in the runtime
- Governed filesystem access and an allowlisted shell
- Scoped local memory, sessions, notes and tasks
- Windows packaging (unsigned pilot build)
- 3,131 of 3,151 automated tests passed on 18 November 2026, with 20 known failures being fixed. No real-user pilot result is claimed yet.

**Conditional**

- Provider conversation needs a configured local or cloud provider
- Web search is approval-gated and depends on external search backends
- SMTP email send is experimental

**Not available or simulated**

- Messaging is simulated; browser and media tools are unavailable; plugins are engineering-only

**Roadmap**

- RAG retrieval memory (not in 0.5.0)
- Rust TUI client (in progress, `clients/rust-tui`)

</details>

---

## Other work

**[CAP](https://github.com/HARI9037/CAP)** is a context-aware workflow assistant I built for an OpenAI hackathon: chat with session memory, tracked workflow state, and a confirmation API that mutating actions must pass. React, Vite, FastAPI, Groq, SQLite. [Live demo](https://cap-mvp-v2.vercel.app). Its core idea, that nothing mutating runs without confirmation, carried into Samaktha as the policy and approval layer.

<details>
<summary><b>CAP: what works and what does not yet</b></summary>

**Works:** health, chat, memory and confirm API routes; SQLite session memory with workflow state; structured JSON replies from the model with safe fallbacks for missing keys, timeouts and parse failures; a React UI with backend health polling and a session panel.

**Not yet (roadmap in the repo):** approve and reject buttons wired to the confirm API, an executor that runs actions after confirmation, and production authentication with user-owned memory.

</details>

<details>
<summary><b>Smaller repositories</b></summary>

- [trafficvision-ai](https://github.com/HARI9037/trafficvision-ai): real-time vehicle detection, tracking and speed estimation with YOLOv8 and ByteTrack.
- [Simple-To-Do-CLI-App](https://github.com/HARI9037/Simple-To-Do-CLI-App): Python task manager with JSON storage.

</details>

---

## Recent activity

<!--LIVE:START-->
_Updated automatically by a scheduled GitHub Action. Run the workflow once to fill this in._
<!--LIVE:END-->

---

## Stack and links

Python, FastAPI, React, Vite, Tailwind, SQLite, pytest. Rust for the Samaktha TUI client (in progress).

[![LinkedIn](https://img.shields.io/badge/LinkedIn-sreehari--r--nair-0A66C2?style=flat&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/sreehari-r-nair/)
[![Portfolio](https://img.shields.io/badge/Portfolio-sreehariii.vercel.app-111827?style=flat)](https://sreehariii.vercel.app)
[![YouTube](https://img.shields.io/badge/YouTube-%40buildwithtommy-FF0000?style=flat&logo=youtube&logoColor=white)](https://www.youtube.com/@buildwithtommy)
