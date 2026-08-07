# Alfred — AI Butler Agent 🤵

An **AI agent with custom tools and live web search**, built with [smolagents](https://github.com/huggingface/smolagents) and a Gradio chat UI. Created for the **Hugging Face AI Agents course** as our group mini project for **SV40503 Artificial Intelligence** (Universiti Malaysia Sabah, Semester 1 2025/2026).

## 🖥️ The interface

![Alfred chat interface](screenshots/01_interface.png)

*The Gradio chat UI — capabilities are listed up front, and the example prompts each exercise a different tool: web search, the calculator, current time, and weather.*

## 🧠 What Alfred can do

Alfred is a `CodeAgent` that *reasons in code* — it decides which tool to call, runs it, and composes the answer:

| Tool | Purpose |
|---|---|
| 🔎 `DuckDuckGoSearchTool` | Live web search for up-to-date answers |
| 🧮 `calculator` | Safe arithmetic evaluation |
| 🕐 `get_current_time` | Current date & time |
| 🌤️ `get_weather_info` | Weather lookups by city |

The agent runs on a Hugging Face **InferenceClientModel** backend and chats through a **Gradio** interface.

## 📂 Files

```
├── alfred.py        # Main app — Alfred agent + custom tools + Gradio UI (also deployed as a HF Space)
├── smolagent.py     # Alternative agent variant using LiteLLM backend
├── main.py          # Minimal smolagents starter (ToolCalling vs Code agent comparison)
├── test.py          # Quick experiments
└── requirements.txt
```

## 🚀 Run it

```bash
pip install -r requirements.txt
export HF_TOKEN=hf_your_token_here   # get one at https://huggingface.co/settings/tokens
python alfred.py                     # opens the Gradio chat in your browser
```

## 👥 Team

Group mini project by **Jason Jy Yamson · Leomark Marcus · Aniq Afham Bin Jamsari · Mohammad Adrian Bin Mohd Adhar** — supervised by Dr. Norhafiza.

## 🙏 Acknowledgements

- [Hugging Face AI Agents Course](https://huggingface.co/learn/agents-course) — course framework & inspiration
- [smolagents](https://github.com/huggingface/smolagents) · [Gradio](https://gradio.app)

---

**Leomark Marcus** — [LinkedIn](https://www.linkedin.com/in/leomarkmarcus) · [GitHub](https://github.com/lmrkmrcs)
