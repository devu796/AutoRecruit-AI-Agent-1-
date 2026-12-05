# AutoRecruit: Autonomous Multi-Agent Screening System 🤖

A lightweight, sequential multi-agent LLM pipeline designed to automate the technical screening process for software engineering candidates. 

This backend proof-of-concept demonstrates API integration, structured data extraction, and fail-safe error handling.

## ⚙️ Architecture & Workflow

The pipeline utilizes two distinct AI agents running sequentially:
1. **Agent 1 (The Parser):** Ingests unstructured candidate profile data and uses strict prompt engineering to extract core technical competencies into a structured format.
2. **Agent 2 (The Interviewer):** Takes the structured output from Agent 1 and dynamically generates highly specific, project-based technical interview questions to evaluate the candidate's true depth of knowledge.

### 🛡️ Production Fail-Safe (Mock Mode)
To ensure system reliability, the architecture includes a fallback mechanism. If the primary LLM API connection fails or times out, the system automatically catches the exception and falls back to a local "Mock Mode" to guarantee continuous execution without crashing.

## 🛠️ Tech Stack
* **Language:** Python
* **AI/LLM:** Google Gemini API (`google-genai`)
* **Core Concepts:** Agentic Workflows, Prompt Engineering, API Integration, Exception Handling

## 🚀 How to Run
1. Clone the repository.
2. Install the required dependencies: `pip install google-genai`
3. Set your API key in the environment variables.
4. Run the script: `python autorecruit_agent.py`
