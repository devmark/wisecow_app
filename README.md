# AccuKnox DevOps Trainee Practical Assessment

**Submitted by:** Subhajit Das  
**Source:** [Wisecow Application](https://github.com/nyrahul/wisecow)

## Problem Statement 1: Containerization and Kubernetes Deployment

**Objective:** Deploy Wisecow on Kubernetes with automated CI/CD and TLS.

**Tech Stack:** AWS EC2, Ubuntu, Docker, Docker Hub, Minikube, GitHub Actions, NGINX Ingress, Python.

### Architecture

```mermaid
flowchart LR
    A[GitHub] --> B[GitHub Actions]
    B --> C[Docker Hub]
    B -->|SSH| D[EC2 / Minikube]
    C --> D
    E[HTTPS Client] --> F[NGINX Ingress]
    F --> G[ClusterIP Service]
    G --> H[Wisecow Pods]
    D -. hosts .-> H
```

### 1. Dockerization

Containerized Wisecow with `fortune`, `cowsay` and `netcat`, exposing port `4499`.

```bash
docker build -t wisecow:v1 .
docker run -d --name wisecow -p 4499:4499 wisecow:v1
curl http://localhost:4499
```

**File:** [Dockerfile](Dockerfile)

![Docker build](screenshots/01-docker-build.png)
![Running container](screenshots/02-docker-container.png)

### 2. Kubernetes Deployment

Deployed Wisecow using Minikube on AWS EC2. The ClusterIP Service forwards port `80` to container port `4499`, while Ingress routes requests for `wisecow.test`.

**Files:** [Deployment](kubernetes/deployment.yml) | [Service](kubernetes/service.yml) | [Ingress](kubernetes/ingress.yml)

```bash
kubectl apply -f kubernetes/
kubectl get pods,svc,ingress
```

Requires configured Minikube, Ingress, TLS secret and container image.

![Kubernetes pods](screenshots/04-kubernetes-pods.png)
![Service and Ingress](screenshots/05-kubernetes-service-ingress.png)

### 3. Continuous Integration (CI)

GitHub Actions triggers on pushes to `main` or manual execution.

| Stage | Action |
|---|---|
| Validate | Lint Kubernetes YAML and test Docker build |
| Provision | Build and push image to Docker Hub |
| Deploy | Deploy updated manifests to EC2 via SSH |

**Secrets:** `DOCKERHUB_USERNAME`, `DOCKERHUB_TOKEN`, `EC2_SSH_KEY`, `EC2_KNOWN_HOSTS`, and deployment target configuration.

**File:** [GitHub Actions workflows](.github/workflows/)

![CI/CD pipeline](screenshots/06-github-actions.png)
![Docker Hub image](screenshots/07-dockerhub.png)

### 4. Continuous Deployment (Challenge Goal)

After a successful image push, GitHub Actions connects to EC2 via SSH and deploys the updated application to Minikube. Use a unique image tag or refresh pods appropriately to ensure the new image is deployed.

```bash
kubectl rollout status deployment/wisecow
```

![Deployment job](screenshots/08-deployment-job.png)
![Rollout status](screenshots/09-rollout-status.png)

### 5. TLS Implementation (Challenge Goal)

Configured NGINX Ingress with a self-signed certificate for `wisecow.test`, stored in the `wisecow-tls` Kubernetes Secret. HTTPS terminates at Ingress; internal traffic uses HTTP.

```bash
curl -k --resolve "wisecow.test:443:$(minikube ip)" https://wisecow.test
```

`-k` bypasses certificate verification for testing only. Use a trusted certificate in production.

![HTTPS response](screenshots/11-https-curl.png)
![Browser output](screenshots/12-browser-https.png)

### 6. Submission Artifacts

The repository contains the application source, Dockerfile, Kubernetes manifests, CI/CD workflow and Python scripts. Confirm public visibility before submission and exclude credentials and private keys.

---

## Problem Statement 2: Python Automation

**Selected objectives:** System Health Monitoring and Application Health Checker.

### Setup

```bash
cd scripts
python3 -m venv venv
source venv/bin/activate
pip install psutil requests
```

### Objective 1: System Health Monitoring

Uses `psutil` to monitor Linux resources and print console alerts when thresholds are exceeded.

| Metric | Alert threshold |
|---|---:|
| CPU | > 80% |
| Memory | > 85% |
| Root disk | > 90% |
| Running processes | > 300 |

```bash
python System_Health_Monitor.py
```

**File:** [System_Health_Monitor.py](scripts/System_Health_Monitor.py)

![System health report](screenshots/13-system-health.png)
![Console alert](screenshots/14-system-alert.png)

### Objective 4: Application Health Checker

Uses `requests` to check application availability. Successful HTTP responses indicate **UP**; unsuccessful responses, connection errors and timeouts indicate **DOWN**.

Configure a reachable application URL and certificate trust for HTTPS.

```bash
python Application_Health_Check.py
```

**File:** [Application_Health_Check.py](scripts/Application_Health_Check.py)

![Application UP](screenshots/15-application-up.png)
![Application DOWN](screenshots/16-application-down.png)

---

## Author

**Subhajit Das** — Cloud / DevOps Engineer

Original application: [nyrahul/wisecow](https://github.com/nyrahul/wisecow). Retain the original license and attribution.
