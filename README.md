# Docker Learning

Small projects from learning Docker, each one fixing a problem the last one left behind.
Part of my [DevOps journey](https://github.com/Arte-17/devops-journey).

## Featured: visitor-counter

A website that counts its visitors. Two containers, one command, and the count survives when the containers are replaced.

```mermaid
flowchart LR
    You([You]) -->|port 5002| Web
    subgraph net["Compose network"]
        Web["web (Flask)"] -->|add 1| Redis["redis (Redis 7)"]
    end
    Redis --> Vol[("redis-data volume")]
```

**Run it**

```bash
git clone https://github.com/Arte-17/docker-learning.git
cd docker-learning/visitor-counter
docker compose up -d
curl localhost:5002
```

```
You are visitor number 1
```

**How it fits together**
- **Compose** starts both containers and puts them on one private network.
- The app connects to a host called `redis`, so the Compose service is called `redis`. The names have to match.
- Redis has no published port, because only the website needs to reach it.
- A **named volume** keeps the count outside the container.

**How I tested the volume:** without it, `docker compose down` then `up` took the count back to 1. With it, the count went from 12 to 13.

**Next:** settings in environment variables, then 3 copies of the website behind nginx.

## All projects

| Project | What it shows | Run it |
|---|---|---|
| [`visitor-counter`](visitor-counter) | Compose, Redis, a named volume | `docker compose up -d` |
| [`hello-flask-mysql`](hello-flask-mysql) | A website and a MySQL database finding each other by name | `docker compose up -d` |
| [`hello-flask`](hello-flask) | Packaging a web app, plus a multi-stage build (200MB down to 185MB) | `docker build -t hello-flask .` |
| [`first-image`](first-image) | My first Dockerfile | `docker build -t first-image .` |

The web projects all use port 5002, so run one at a time.

## Also covered
- Pushing images to **Docker Hub** and to a private **AWS ECR** repo, then running Compose from the ECR image.
- Debugging a `500` error: the website had started before MySQL was ready. `depends_on` controls start order, not readiness.

## Good to know
- The Python apps are small demos that were given to me, the way a developer would hand over an app. The Dockerfiles and Compose files are my part.
- The MySQL password is a throwaway demo value. Real secrets don't belong in a repo.
