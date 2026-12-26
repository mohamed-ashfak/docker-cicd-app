# Dockerised Web App with CI Pipeline

## Architecture

[![docker-cicd-app architecture diagram](https://gitdiagram.com/mohamed-ashfak/docker-cicd-app/diagram.png)](https://gitdiagram.com/mohamed-ashfak/docker-cicd-app)

A personal learning/portfolio project by **Mohamed Ashfak** (Sharjah, UAE),
built with AI assistance to practise DevOps fundamentals. This is not
production or employer work — it demonstrates the workflow end to end:
code → tests → Docker image → automated CI checks on every push.

## What it does

A tiny Python web app (standard library only, no pip installs) with two endpoints:

- `GET /` — JSON greeting showing app name and version
- `GET /health` — JSON health status used by Docker and Kubernetes health checks

App name/version/port are configurable through environment variables
(`APP_NAME`, `APP_VERSION`, `PORT`), which is how the same image is reused
across environments.

## Architecture

```
Developer pushes code
        |
        v
GitHub Actions CI (.github/workflows/ci.yml)
  1. Check out code
  2. Run unit tests (python3 -m unittest)
  3. Build Docker image (tagged with commit SHA)
  4. Smoke-test: run container, curl /health
        |
        v
Docker image ready to deploy (see kubernetes-deployment project)
```

The Dockerfile uses a small Alpine-based Python image, runs as a non-root
user, and defines a `HEALTHCHECK` against `/health`.

## How to run

Without Docker:

```bash
python3 app.py
# in another terminal:
curl http://127.0.0.1:8080/health
```

With Docker:

```bash
docker build -t docker-cicd-app:1.0.0 .
docker run -d -p 8080:8080 docker-cicd-app:1.0.0
curl http://127.0.0.1:8080/health
```

With Docker Compose:

```bash
docker compose up --build
```

Run the tests:

```bash
python3 -m unittest discover tests -v
```

## What I learned

- Difference between a Docker **image** (the packaged template) and a
  **container** (a running instance of it).
- Why containers should run as a non-root user and expose a health endpoint.
- How CI catches broken code early: tests and an image build run
  automatically on every push, before anything is deployed.
- Tagging images with the commit SHA makes every build traceable to exact code.
- Environment variables keep configuration out of the image (12-factor style).

## Interview talking points

- "I built a small app, containerised it, and automated testing and image
  builds with GitHub Actions — every push is verified the same way."
- Explain each Dockerfile instruction and why Alpine + non-root were chosen.
- Explain what the smoke test proves (container starts and serves traffic),
  and what it does not prove (load, security, real user behaviour).
- Next steps I would add: push the image to a registry (Docker Hub/ECR),
  add linting, and deploy automatically to a staging environment (CD).
