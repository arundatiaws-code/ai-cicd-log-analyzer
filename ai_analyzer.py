import os
import subprocess
from langchain_openai import ChatOpenAI
from crewai import Agent, Task, Crew

os.environ["OPENAI_API_KEY"] = os.getenv("GROQ_API_KEY", "")
os.environ["OPENAI_API_BASE"] = "https://groq.com"

logs = subprocess.check_output(
    ["docker", "logs", "--tail", "30", "my-web-app"],
    stderr=subprocess.STDOUT
).decode("utf-8")

llm = ChatOpenAI(model="llama-3.1-8b-instant")

analyst = Agent(
    role="DevOps Log Analyst",
    goal="Find errors in Docker logs and suggest simple fixes",
    backstory="You are an expert cloud engineer helping debug crashed containers.",
    llm=llm
)

task = Task(
    description=f"Analyze these logs and give 3 simple steps to fix any errors found:\n\n{logs}",
    expected_output="Root cause and 3 bulleted recovery steps.",
    agent=analyst
)

crew = Crew(agents=[analyst], tasks=[task])
print("\n=== AI DIAGNOSTIC REPORT ===")
print(crew.kickoff())
