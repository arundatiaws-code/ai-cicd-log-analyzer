import os
import subprocess
from openai import OpenAI

client = OpenAI(
    api_key=os.getenv("GROQ_API_KEY"),
    base_url="https://" + "api.groq" + ".com/openai/v1"
)

logs = subprocess.check_output(
    ["docker", "logs", "--tail", "30", "my-web-app"],
    stderr=subprocess.STDOUT
).decode("utf-8")

response = client.chat.completions.create(
    model="llama-3.1-8b-instant",
    messages=[
        {"role": "system", "content": "You are an expert DevOps SRE log analyst."},
        {"role": "user", "content": f"Analyze these container logs, identify the root cause, and give 3 clear recovery steps:\n\n{logs}"}
    ]
)

print("\n=== AI DIAGNOSTIC REPORT ===")
print(response.choices[0].message.content)
