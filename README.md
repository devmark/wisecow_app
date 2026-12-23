# AccuKnox DevOps Trainee Practical Assessment

**Submitted by:** Subhajit Das  
**Source:** [Wisecow Application](https://github.com/nyrahul/wisecow)

## Problem Statement 1: Containerization and Kubernetes Deployment

**Objective:** Deploy Wisecow on Kubernetes with automated CI/CD and TLS.

**Tech Stack:** AWS EC2, Ubuntu, Docker, Docker Hub, Minikube, GitHub Actions, NGINX Ingress, Python.

### Prerequisites

This project was implemented and tested on an AWS EC2
instance running Ubuntu Linux.

#### Infrastructure Requirements

| Component | Recommended Configuration |
|---|---|
| Cloud Provider | AWS |
| Instance | EC2 t3.medium or equivalent |
| Operating System | Ubuntu Linux |
| CPU | 2 vCPUs |
| RAM | 4 GB |
| Storage | 20 GB or more |
| Security Group | SSH (22), HTTP (80), HTTPS (443) as required |

#### Required Tools

| Tool | Purpose |
|---|---|
| Git | Repository cloning and version control |
| Docker | Container build and runtime |
| Minikube | Kubernetes cluster |
| kubectl | Kubernetes resource management |
| NGINX Ingress Controller | HTTP/HTTPS traffic routing |
| OpenSSL | TLS certificate generation |
| Python 3 | Automation scripts |
| pip and venv | Python dependency management |
| curl | Application and HTTPS verification |

#### Additional Requirements

- GitHub account with GitHub Actions enabled.
- Docker Hub account and access token.
- SSH access to the EC2 instance.
- Running Minikube cluster with the Ingress addon enabled.

#### Verify Installed Tools

```bash
git --version
docker --version
minikube version
kubectl version --client
openssl version
python3 --version
curl --version
```

### Architecture Diagram
![architecture Diagram](./screenshots/architecture.png)


### 1. Dockerization

Containerized Wisecow with `fortune`, `cowsay` and `netcat`, exposing port `4499`.

```bash
docker build -t wisecow:v1 .
docker run -d --name wisecow -p 4499:4499 wisecow:v1
curl http://localhost:4499
```

**File:** [Dockerfile](Dockerfile)

![Docker build](./screenshots/dockerfile.png)
![Running container](./screenshots/bash-container.png)
![Running website](./screenshots/website.png)

### 2. Kubernetes Deployment

Deployed Wisecow using Minikube on AWS EC2. The ClusterIP Service forwards port `80` to container port `4499`, while Ingress routes requests for `wisecow.test`.

**Files:** [Deployment](kubernetes/deployment.yml) | [Service](kubernetes/service.yml) | [Ingress](kubernetes/ingress.yml)

```bash
kubectl apply -f kubernetes/
kubectl get pods,svc,ingress
```

Requires configured Minikube, Ingress, TLS secret and container image.

![Kubernetes pods](./screenshots/kubernetes-pods.png)

### 3. Continuous Integration (CI)

GitHub Actions triggers on pushes to `main` or manual execution.

| Validate | Lint Kubernetes YAML and test Docker build |
| Provision | Build and push image to Docker Hub |
| Deploy | Deploy updated manifests to EC2 via SSH |

**Secrets:** `DOCKERHUB_USERNAME`, `DOCKERHUB_TOKEN`, `EC2_SSH_KEY`, `EC2_KNOWN_HOSTS`, and deployment target configuration.

**File:** [GitHub Actions workflows](.github/workflows/)

![CI/CD pipeline](./screenshots/github-actions.png)
![Docker Hub image](./screenshots/dockerhub.png)

### 4. Continuous Deployment (Challenge Goal)

After a successful image push, GitHub Actions connects to EC2 via SSH and deploys the updated application to Minikube. Use a unique image tag or refresh pods appropriately to ensure the new image is deployed.

```bash
kubectl rollout status deployment/wisecow
```
![Rollout status](./screenshots/rollout-status.png)

### 5. TLS Implementation (Challenge Goal)

Configured NGINX Ingress with a self-signed TLS
certificate for `wisecow.test`.

**1. Generate TLS Certificate**

```bash
mkdir -p ~/wisecow-tls
cd ~/wisecow-tls

openssl req -x509 -nodes -days 365 -newkey rsa:2048 \
  -keyout tls.key \
  -out tls.crt \
  -subj "/CN=wisecow.test" \
  -addext "subjectAltName=DNS:wisecow.test"

chmod 600 tls.key
```

**2. Create Kubernetes TLS Secret**

```bash
kubectl create secret tls wisecow-tls \
  --cert=tls.crt \
  --key=tls.key
```

**3. Apply Ingress Configuration**

From the project root directory:

```bash
kubectl apply -f kubernetes/ingress.yml
```

**4. Test HTTPS Connectivity**

```bash
curl -k --resolve "wisecow.test:443:$(minikube ip)" \
  https://wisecow.test
```

HTTPS terminates at NGINX Ingress, while internal
communication uses HTTP.

**Note:** The self-signed certificate is valid for 365 days.
The `-k` flag bypasses certificate verification for testing only.

![HTTPS response](./screenshots/https.png)
![TLS output](./screenshots/tls.png)


## Problem Statement 2: Python Automation

**Selected objectives:** System Health Monitoring and Application Health Checker.

### Setup and Dependencies

Run the `setup.sh` script to install Python, create a virtual
environment, and install the required dependencies (`psutil`
and `requests`).

```bash
cd scripts
chmod +x setup.sh
./setup.sh
source venv/bin/activate
```

**File:** [setup.sh](scripts/setup.sh)

### Required Dependencies

| Dependency | Purpose |
|---|---|
| Python 3 | Script execution |
| python3-venv | Virtual environment |
| psutil | System resource monitoring |
| requests | Application health checking |

Once the setup is complete, execute the Python scripts
from the activated virtual environment.

### Objective 1: System Health Monitoring

Uses `psutil` to monitor Linux resources and print console alerts when thresholds are exceeded.

| Metric | Alert threshold |
| CPU | > 80% |
| Memory | > 85% |
| Root disk | > 90% |
| Running processes | > 300 |

```bash
source venv/bin/activate
python System_Health_Monitor.py
```

**File:** [System_Health_Monitor.py](scripts/System_Health_Monitor.py)

![System health report](./screenshots/system-health.png)


### Objective 4: Application Health Checker

Uses `requests` to check application availability. Successful HTTP responses indicate **UP**; unsuccessful responses, connection errors and timeouts indicate **DOWN**.

Configure a reachable application URL and certificate trust for HTTPS.

```bash
source venv/bin/activate
python Application_Health_Check.py
```

**File:** [Application_Health_Check.py](scripts/Application_Health_Check.py)

![Application DOWN](./screenshots/application-down.png)
![Application UP](./screenshots/application-up.png)

---

## Author

**Subhajit Das** — Cloud / DevOps Engineer

Original application: [nyrahul/wisecow](https://github.com/nyrahul/wisecow). Retain the original license and attribution.
