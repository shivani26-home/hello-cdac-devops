# Hello CDAC — DevOps Mini Project

A small Python HTTP application packaged with Docker and deployed through Docker Compose. Jenkins automates checkout, validation, image build, Docker Hub push, deployment, and verification.

## Application
- `GET /` returns the Hello CDAC JSON response.
- `GET /health` is used for health checks.
- Listens on port `8000`.

## Run locally
```bash
python3 app.py
curl http://localhost:8000/
```
Stop with Ctrl+C.

## Docker
```bash
docker build -t hello-cdac:local .
docker run --rm -d --name hello-cdac-local -p 8000:8000 hello-cdac:local
curl http://localhost:8000/
docker ps
docker logs hello-cdac-local
docker stop hello-cdac-local
```

## Docker Compose
```bash
export DOCKERHUB_USERNAME=YOUR_DOCKERHUB_USERNAME
export IMAGE_NAME=hello-cdac
export IMAGE_TAG=latest
docker compose config
docker compose up -d --build
docker compose ps
curl http://localhost:8000/
docker compose down
```

## Git exercise
```bash
git init -b master
git add .
git commit -m "Initial commit: Hello CDAC application"
git switch -c b1
# Edit app.py, then:
git diff
git add app.py
git commit -m "Update application response"
git log --oneline --graph --all
git revert HEAD
git log --oneline --graph --all
git switch master
git merge b1
```
`git revert` creates a new commit that reverses a previous commit; it preserves history.

## Jenkins configuration
1. Install Pipeline and Git plugins (and GitHub integration if using webhooks).
2. Ensure the Jenkins agent has `git`, `python3`, `docker`, Docker Compose v2 (`docker compose`), and `curl`.
3. Add a Jenkins username/password credential with ID `dockerhub-credentials`. Use your Docker Hub username and a Docker Hub access token as the password.
4. Create a Pipeline job using your GitHub repository and the `Jenkinsfile`; configure branch `*/master`.
5. Set Jenkins environment variable `DOCKERHUB_USERNAME` to your Docker Hub username.
6. Configure a GitHub webhook to notify Jenkins on pushes, or enable SCM polling.
7. Run the job. It pushes build-number and `latest` tags, then deploys to the Jenkins agent on port 8000.

## Notes
- This sample deploys to the same Ubuntu machine/agent where Jenkins runs. Port 8000 must be free.
- The Jenkins agent user must be able to run Docker. Adding `jenkins` to the `docker` group effectively grants root-level privileges; do this only on a trusted lab machine.
- Never commit passwords, access tokens, or private keys.
- For remote production deployment, replace local Compose commands with a secured remote deployment method.
