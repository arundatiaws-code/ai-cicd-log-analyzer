# AI-Enhanced CI/CD Pipeline & Automated Log Analyzer

An automated DevOps CI/CD pipeline built with **Jenkins**, **Docker**, **Python**, and **LLM Inference** that builds a containerized microservice, simulates production failures, and generates real-time root cause analysis and recovery steps directly inside the build console.

## Architecture & Workflow
1. **Source Control (GitHub):** Hosts the Flask application (`app.py`), `Dockerfile`, declarative `Jenkinsfile`, and Python diagnostic agent (`ai_analyzer.py`).
2. **CI/CD Automation (Jenkins on AWS EC2):** Pulls the latest commit, builds the Docker container image, and deploys the service on port `5000`.
3. **Incident Simulation:** Triggers the `/crash` endpoint to generate realistic critical errors (`Database connection timeout`, `OutOfMemoryError`) in container logs.
4. **AI Log Diagnostics:** Injects the API key securely via Jenkins Credentials (`withCredentials`), extracts live container logs via `docker logs`, and outputs a structured root-cause report with 3 actionable recovery commands.

## Tech Stack
* **Cloud & Compute:** AWS EC2 (Ubuntu Linux)
* **CI/CD & Containers:** Jenkins (Declarative Pipeline), Docker
* **AI & Scripting:** Python 3, OpenAI-compatible SDK (`openai/gpt-oss-20b`), Subprocess log parsing

## Live Pipeline Output & AI Diagnostic Report
![Jenkins AI Diagnostic Report](log-analyzerOutput.png)
