# DevOps Demo App

A small Flask application for a GitHub + Jenkins + Docker practical.

## Run locally

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

Open http://localhost:5000 and http://localhost:5000/health.

## Build and run with Docker

```bash
docker build -t devops-demo-app:latest .
docker run -d --name devops-demo-app -p 5000:5000 devops-demo-app:latest
```

To stop and remove the container:

```bash
docker rm -f devops-demo-app
```

## Jenkins

Create a Pipeline job in Jenkins, select Pipeline script from SCM,
choose Git, enter your GitHub repository URL and branch (main),
and set Script Path to Jenkinsfile.

The Jenkins agent must have Git, Docker CLI, access to the Docker daemon,
and curl installed. This Jenkinsfile uses sh, so use a Linux-based agent.
