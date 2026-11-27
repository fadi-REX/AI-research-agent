# AI Research Agent

An AI-powered research assistant built with **Python, LangChain, LangGraph, and OpenAI**. It uses an AI agent to research topics, retrieve information from external sources, generate structured reports, and save research results into text files.

## Features

- **AI-Powered Research:** Uses OpenAI to analyze queries and generate research reports.
- **Web Search:** Retrieves information using DuckDuckGo.
- **Wikipedia Integration:** Uses the Wikipedia API for additional information.
- **AI Agent & Tool Calling:** Selects and executes tools based on the research task.
- **Structured Output:** Uses Pydantic to organize research responses.
- **File Storage:** Saves research reports into text files with timestamps.
- **Error Handling:** Implements retry logic for external search operations.

## Technologies Used

- **Python** – Main programming language.
- **LangChain** – LLM application development and tool integration.
- **LangGraph** – Agent execution and workflow orchestration.
- **OpenAI API** – Language model for research and reasoning.
- **DuckDuckGo** – Web search integration.
- **Wikipedia API** – Information retrieval.
- **Pydantic** – Structured data validation.
- **PydanticOutputParser** – Parsing structured LLM responses.
- **Python-dotenv** – Environment variable management.

## Project Architecture

```text
              User Query
                  |
                  v
             LangChain Agent
                  |
                  v
            LangGraph Runtime
                  |
          +-------+-------+
          |       |       |
          v       v       v
      DuckDuckGo Wikipedia Save Tool
          |       |       |
          +-------+       |
                  |       |
                  v       v
              OpenAI Model
                  |
                  v
           Pydantic Parser
                  |
                  v
           Research Report
                  |
                  v
              Text File
```

## Project Structure

```text
AI-Research-Agent/
│
├── main.py              # Main application and agent setup
├── tools.py             # Custom tools and integrations
├── requirements.txt     # Project dependencies
├── README.md            # Project documentation
├── .env                 # API keys (not uploaded)
└── .gitignore           # Git exclusions
```

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/ai-research-agent.git
cd ai-research-agent
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project directory:

```env
OPENAI_API_KEY=your_openai_api_key
```

### 5. Run the application

```bash
python main.py
```

## Example Usage

```text
What can I research for you?
PC monitors and save to a file
```

The agent retrieves information using its available tools, generates a structured research report, and saves it to a local text file when requested.

## Concepts Demonstrated

- Large Language Models (LLMs)
- AI Agents and Tool Calling
- LangChain and LangGraph
- Prompt Engineering
- Structured Outputs with Pydantic
- API Integration
- Python File Handling
- Error Handling and Retry Mechanisms

## Future Improvements

- Integrate additional search providers such as Tavily.
- Improve source verification and citations.
- Generate PDF and Markdown reports.
- Add a graphical interface using Streamlit.
- Implement conversation memory.
- Integrate academic research sources such as arXiv.

## Author

**Fadi Abdessalem**
