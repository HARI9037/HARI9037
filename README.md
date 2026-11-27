# Hi, I'm Sreehari R Nair (Tommy) 👋

### AI Agent Systems Builder

I'm a second-year B.Tech CSE (AI) student at MITS, Kochi, focused on building *AI systems that are reliable, controllable, and actually useful*.

I'm interested in the engineering problems behind AI agents: *planning, memory, tool use, execution, model routing, security, and human-in-the-loop control*.

🎯 *Looking for:* a paid, on-site AI / Python internship, June to July 2027, in Kerala or elsewhere in India.

---

## 🚀 What I'm Building

### 🧠 [Samaktha](https://github.com/HARI9037/Samaktha)

*A local-first, Windows-first harness for any model, with permissions and memory built into the protocol itself.*

Samaktha keeps planning and execution strictly separate. The model proposes, and deterministic code decides what is allowed.

* 🛡️ *CAP*: governance, policy, approval, and signed permits for each action
* 🧠 *GAMBIT*: deterministic planner with no execution rights
* ⚙️ *Runtime*: executes only actions with a valid permit
* 🔀 *Router*: model and provider selection
* 🧩 *Tools & Providers*: controlled external interaction
* 💾 *Memory*: scoped sessions, notes and tasks (keyword search on SQLite)
* 🔎 *Observer*: tracks each action as requested, authorized, executed, verified
* 🖥️ *Windows TUI*: terminal interface (Rust client in progress)

> *Think in cloud → Act locally → Confirm everything.*

📊 *Status:* v0.5.0, controlled-pilot stage. 3,131 of 3,151 automated tests passed on 18 November 2026, with 20 known failures I'm fixing. No real-user pilot result is claimed yet.

🛣️ *Roadmap, not shipped yet:* RAG retrieval memory, Rust TUI client.

Built for weak hardware on purpose: 4-core / 8GB target, under 50MB binary.

---

### 🤖 [CAP: Context-Aware Partner](https://github.com/HARI9037/CAP)

My earlier AI workflow assistant, built for the OpenAI x Outskill hackathon around one principle:

> *Nothing that changes things runs without confirmation.*

CAP combines:

* React + Vite frontend
* FastAPI backend
* LLM orchestration with Groq
* SQLite session memory
* Workflow state tracking
* Human confirmation for mutating actions
* Safe fallback behavior

CAP became the foundation for the policy and approval layer that later grew into Samaktha.

---

## 🛠️ Current Technical Focus

text
AI Agents
├── Agent Architecture
├── Permissions & Security
├── Model Routing
├── Memory Systems
├── Tool Execution
└── Human-in-the-Loop Systems

Engineering
├── Python
├── FastAPI
├── React
├── SQLite
├── Rust (learning, for the TUI)
├── Git & GitHub
└── System Architecture


---

## 🧪 How I Like to Build

I design the system and direct coding agents (Claude Code), then check their work against reports, tests and commits. I trust evidence over claims.

*Clear boundaries → observable execution → controlled side effects → explicit state → testable behavior*

When something breaks, I want to understand *why*, not just patch the symptom.

---

## 📌 Current Focus

* 🔧 Fixing the remaining test failures in Samaktha
* 🖥️ Finishing the Rust TUI client
* 🔐 Improving security and execution boundaries
* 💾 Building better memory (RAG)
* 🎓 Strengthening my software engineering fundamentals

---

## 🏆 Selected Work

| Project         | Focus                               | Status         |
| --------------- | ----------------------------------- | -------------- |
| 🧠 *Samaktha* | Local-first AI agent harness        | 🚧 Active      |
| 🤖 *CAP*      | Context-Aware AI Workflow Assistant | ✅ Hackathon MVP |

---

## 🔗 Connect

* 💼 [LinkedIn](https://www.linkedin.com/in/sreehari-r-nair/)
* 🐙 [GitHub](https://github.com/HARI9037)
* 🎥 [YouTube: buildwithtommy](https://www.youtube.com/@buildwithtommy)
* 🌐 [Portfolio](https://sreehariii.vercel.app)

---

### ⚡ Build. Break. Understand. Rebuild.

I'm not trying to build another chatbot. I'm interested in what reliable AI systems should look like underneath the interface.
