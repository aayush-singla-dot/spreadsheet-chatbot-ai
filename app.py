from langchain_experimental.agents import create_csv_agent
from langchain_community.llms import Ollama

# Use local model
llm = Ollama(model="llama3")

agent = create_csv_agent(
    llm,
    "data.csv",
    verbose=True,
    allow_dangerous_code=True
)

while True:
    query = input("Ask something: ")
    
    if query.lower() == "exit":
        break

    response = agent.run(query)
    print("Answer:", response)
    