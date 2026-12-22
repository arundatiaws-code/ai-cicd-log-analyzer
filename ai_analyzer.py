import subprocess
from langchain_aws import ChatBedrock
from crewai import Agent, Task, Crew

logs = subprocess.check_output(["docker", "logs", "--tail", "30", "my-web-app"], stderr=subprocess.STDOUT).decode("utf-8")

llm = ChatBedrock(model_id="anthropic.claude-3-haiku-20240307-v1:0", region_name="us-east-1")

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
