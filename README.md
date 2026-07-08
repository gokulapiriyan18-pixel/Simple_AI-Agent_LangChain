# 🤖 Math AI Agent using LangChain & Groq

A simple yet powerful **AI Agent** built using **Python**, **LangChain**, and the **Groq API** that demonstrates **tool calling**, **multi-step reasoning**, and **agent execution tracing**.

Unlike a traditional calculator, the agent understands natural language queries, decides which tools to use, executes them sequentially, and generates the final answer.

---

## 🚀 Features

- 🧠 Understands natural language mathematical queries
- 🔧 Uses custom tools instead of performing calculations directly
- 🔄 Multi-step reasoning using sequential tool calls
- 📋 Displays a clean execution trace
- ⚡ Powered by Groq's ultra-fast inference
- 🤖 Uses **OpenAI GPT-OSS-120B** through the Groq API

---

## 🛠️ Tech Stack

- Python
- LangChain
- LangChain-Groq
- OpenAI GPT-OSS-120B (via Groq)
- python-dotenv

---

# 📂 Project Structure

```
Simple-AI-Agent/
│
├── agent.py                 # Main AI Agent
├── README.md
├── requirements.txt
├── .gitignore
├── .env.example
└── screenshots/
    └── execution-trace.png
```

---

# 🧰 Available Tools

The AI agent currently has access to the following custom tools:

| Tool | Description |
|------|-------------|
| ➕ Add | Adds two numbers |
| ✖ Multiply | Multiplies two numbers |
| ➗ Divide | Divides one number by another |
| √ Square Root | Computes the square root of a number |

---

# ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/gokulapiriyan18-pixel/Simple_AI-Agent_Langchain.git

cd simple-ai-agent
```

---

### 2. Create a Virtual Environment

```bash
python -m venv langchain-env
```

Windows

```bash
langchain-env\Scripts\activate
```

Linux / macOS

```bash
source langchain-env/bin/activate
```

---

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 4. Create a `.env` file

```env
GROQ_API_KEY=your_groq_api_key_here
```

Get your free API key from:

https://console.groq.com/

---

### 5. Run the Agent

```bash
python agent.py
```

---

# 💬 Example Query

```
What is 15 * 20, divided by 5, square root of the answer, and finally add 18 to it?
```

---

# 🤖 Agent Execution Flow

```
User Question
      │
      ▼
Language Model
      │
      ▼
Decides which tool to call
      │
      ▼
Runs Tool
      │
      ▼
Gets Result
      │
      ▼
Uses Result for Next Tool
      │
      ▼
Final Answer
```

---

# 📸 Execution Trace

The agent displays every step of its reasoning process.

Example:

```
1. User Asked

↓

2. Agent Decision

↓

3. Tool Observation

↓

4. Agent Decision

↓

5. Tool Observation

↓

Final Answer


---

# 🧠 What I Learned

This project helped me understand:

- LangChain Agents
- AI Tool Calling
- Function Calling
- Multi-Step Reasoning
- Prompt Engineering
- Environment Variables
- Groq API Integration
- Agent Execution Tracing

---

# 🚀 Future Improvements

- 🌦️ Weather Tool
- 🌐 Web Search Tool
- 📄 PDF Question Answering (RAG)
- 📧 Email Summarization Agent
- 🗃️ SQL Database Agent
- 🧠 Memory Support
- 🤖 Multi-Agent Workflows

---
# Author
- Gokula Piriyan M A

# ⭐ About

This project was built as part of my journey into **AI Engineering** and **Agentic AI** to better understand how modern LLM-powered applications use tools to solve complex tasks.

If you found this project useful, consider giving it a ⭐ on GitHub!