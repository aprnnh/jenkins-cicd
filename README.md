# Task 2: Jenkins CI/CD Pipeline

A small Python web app that Jenkins builds, tests and deploys with Docker.

## Files
- `app.py` - the web app
- `test_app.py` - unit test
- `Dockerfile` - image for the app
- `Jenkinsfile` - pipeline with Build, Test and Deploy stages
- `jenkins.Dockerfile` - Jenkins image with the Docker CLI

## How to run
1. `docker build -t my-jenkins -f jenkins.Dockerfile .`
2. `docker run -d --name jenkins -u root -p 8080:8080 -v jenkins_home:/var/jenkins_home -v /var/run/docker.sock:/var/run/docker.sock my-jenkins`
3. Open http://localhost:8080, finish setup, and create a Pipeline job using "Pipeline script from SCM" pointing to this repository (branch `main`).
4. Click **Build Now** once. After that, Jenkins polls the repository every minute and builds new commits.
5. Open http://localhost:5000 to see the deployed app.

Note: running Jenkins as root with the Docker socket is for local learning only.

## Screenshots
Add to a `screenshots` folder: the successful stages, the console output, and the app in the browser.
