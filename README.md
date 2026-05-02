#  AI Spreadsheet Chatbot

An AI-powered chatbot that allows users to query spreadsheet (CSV) data using natural language.

##  Features
- Upload any CSV file
- Ask questions in natural language
- Get instant answers using AI
- Chat-based UI using Streamlit

##  Tech Stack
- Python
- LangChain (CSV Agent)
- Ollama (Local LLM)
- Pandas
- Streamlit

##  How It Works
1. User uploads a CSV file
2. LLM interprets the query
3. Agent generates Python code
4. Executes on dataset
5. Returns answer

##  Run Locally

```bash
pip install -r requirements.txt
streamlit run app_ui.py