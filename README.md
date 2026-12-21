# TaskFlow: 3-Tier Dockerized To-Do App

A to-do web app with a frontend, a backend API and a PostgreSQL database. Every part runs in Docker containers, and the app is deployed on AWS EC2.

## Why I built this
I had watched Docker tutorials but didn't really understand volumes, networking, multi-stage builds and Compose. I built this project to practice them hands-on and to put a working end-to-end DevOps project in my portfolio.

## Architecture
Browser -> Frontend (nginx) -> Backend (Python Flask + gunicorn) -> PostgreSQL -> Volume

- Only the frontend is exposed to the internet.
- The backend and database are reachable only inside the Docker network.
- Database data is stored in a Docker volume, so it survives container deletion.

## Tech stack
Docker, Docker Compose, Python (Flask), gunicorn, PostgreSQL 16, nginx, GitHub, Docker Hub, AWS EC2 (Ubuntu), SSH

## Features
- Add, complete and delete tasks
- Colorful UI with a pop-up message and confetti when a task is completed
- Data persists across container restarts

## Run it locally
    docker compose up -d --build
Then open http://localhost:8081

## Deployment (AWS EC2)
1. Launched an Ubuntu EC2 instance and connected with an SSH key pair.
2. Installed Docker and Docker Compose.
3. Pushed the images to Docker Hub.
4. Pulled the images on the server and ran them with Docker Compose.
5. Opened port 8081 in the security group.

## What I learned
- Volumes: data stays safe even if the database container is deleted. I tested this myself.
- Networking: containers on the same network find each other by name.
- Multi-stage builds: a small final image, running as a non-root user.
- Docker Compose: one file and one command start the whole stack.
- Docker Hub, GitHub, AWS and SSH: tagging, pushing and pulling images, version control, EC2 key pairs and security groups.
- Debugging: reading container logs and fixing real errors.

## Problems I solved
- A port was already in use, so I changed the published port.
- nginx crashed with "host not found in upstream". I fixed it by making nginx resolve the backend name when a request arrives.
- SSH host key and key path errors while connecting to AWS.

## Next steps
CI/CD with GitHub Actions, image scanning with Trivy, moving secrets out of the Compose file, HTTPS.
