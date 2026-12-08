# AccuKnox DevOps Assessment – WiseCow

A containerized WiseCow application deployed on Kubernetes with Docker, GitHub Actions CI/CD, GitHub Container Registry (GHCR), Traefik Ingress, HTTPS/TLS, and Python-based health monitoring.

## 1. Project Overview

This project demonstrates an end-to-end DevOps deployment covering:

- Docker containerization
- Kubernetes deployment with two replicas
- Kubernetes Service and Ingress
- Traefik reverse proxy
- HTTPS/TLS certificate configuration
- GitHub Actions CI/CD automation
- GitHub Container Registry (GHCR)
- Application health monitoring
- System resource monitoring
- Container security and resource management

## 2. Architecture

```text
                   User
                     |
                     v
              Traefik Ingress
                     |
                  HTTPS/TLS
                     |
                     v
             Kubernetes Service
                     |
                     v
              WiseCow Deployment
                /          \
               v            v
             Pod 1         Pod 2
               \            /
                \          /
                 WiseCow App
                 Python Server
                     |
              Fortune + Cowsay
```

## 3. Technology Stack

| Component | Technology |
|---|---|
| Application | Python |
| Containerization | Docker |
| Base image | Debian Bookworm Slim |
| Orchestration | Kubernetes |
| Ingress Controller | Traefik |
| CI/CD | GitHub Actions |
| Container Registry | GitHub Container Registry |
| Monitoring | Python, psutil |
| Security | TLS, non-root containers |

## 4. Docker Implementation

The application is packaged using a Dockerfile.

Features:
- Debian Bookworm Slim base image
- Python, Cowsay and Fortune utilities
- Non-root container execution
- Application port 4499
- Reduced image package footprint

Build the Docker image:

```bash
docker build -t wisecow:1.3 .
```

Run locally:

```bash
docker run -d -p 4499:4499 --name wisecow wisecow:1.3
```

Access:

```text
http://localhost:4499
```

Health endpoint:

```text
http://localhost:4499/healthz
```

## 5. Kubernetes Deployment

The application is deployed with two replicas.

Configuration includes:
- Deployment with two replicas
- ClusterIP Service
- Readiness and liveness probes
- CPU and memory requests and limits
- Non-root execution
- Privilege escalation disabled
- Linux capabilities dropped

Verify deployment:

```bash
kubectl get deployments
kubectl get pods -o wide
kubectl get services
```

Check rollout:

```bash
kubectl rollout status deployment/wisecow
```

## 6. Container Registry

The Docker image is published to GitHub Container Registry.

Repository:

```text
ghcr.io/ksanthusanthu14-cyber/accuknox-devops-assessment
```

Deployed image:

```text
ghcr.io/ksanthusanthu14-cyber/accuknox-devops-assessment:f06b3ad
```

The GHCR package is configured for public visibility.

## 7. CI/CD Pipeline

GitHub Actions automates the Docker build and publishing process.

Workflow:

```text
GitHub Repository
       |
       v
GitHub Actions
       |
       v
Docker Buildx
       |
       v
Docker Image Build
       |
       v
GitHub Container Registry
       |
       v
Published Image
```

Pipeline features:
- Automated builds on pushes to main
- Pull request build validation
- Manual workflow execution
- Commit SHA image tags
- Latest image tag on the default branch
- GHCR authentication using GITHUB_TOKEN

Workflow file:

```text
.github/workflows/docker-build.yml
```

## 8. HTTPS and TLS Security

The application is exposed through Traefik Ingress.

Configuration:

| Setting | Value |
|---|---|
| Ingress | wisecow-ingress |
| Ingress class | traefik |
| Hostname | wisecow.local |
| Service | wisecow |
| Service port | 4499 |
| TLS Secret | wisecow-tls |

The TLS certificate includes the hostname `wisecow.local`.

HTTPS was tested using certificate verification:

```powershell
curl.exe --cacert .\wisecow-tls.crt --resolve wisecow.local:8443:127.0.0.1 https://wisecow.local:8443/
```

Verified response:

```text
HTTP 200 OK
```

## 9. Health Monitoring

Two Python monitoring scripts are included.

### Application Health Monitoring

File:

```text
scripts/application_health.py
```

Features:
- HTTP health endpoint monitoring
- Response time measurement
- HTTP status verification
- Error handling
- Logging

The target URL can be configured through the `APP_URL` environment variable.

### System Health Monitoring

File:

```text
scripts/system_health.py
```

Features:
- CPU utilization monitoring
- Memory utilization monitoring
- Disk utilization monitoring
- Configurable threshold checks
- Warning logs

Default thresholds:

| Resource | Threshold |
|---|---:|
| CPU | 80% |
| Memory | 80% |
| Disk | 85% |

The system monitoring script requires the Python `psutil` package.

## 10. Project Structure

```text
AccuKnox-DevOps-Assessment/
│
├── .github/
│   └── workflows/
│       └── docker-build.yml
│
├── k8s/
│   ├── deployment.yaml
│   ├── service.yaml
│   └── ingress.yaml
│
├── scripts/
│   ├── application_health.py
│   └── system_health.py
│
├── Dockerfile
├── server.py
├── wisecow.sh
├── .dockerignore
├── .gitignore
├── LICENSE
└── README.md
```

## 11. Deployment Verification

The following results were verified in the Kubernetes environment:

- Kubernetes node status: Ready
- WiseCow deployment: 2/2 available replicas
- WiseCow application pods: 2/2 Running
- Traefik deployment: 1/1 available
- Ingress configuration: Present
- TLS secret: Present
- HTTPS response: HTTP 200 OK
- Certificate verification: Successful

## 12. Conclusion

The WiseCow DevOps project demonstrates containerization, Kubernetes orchestration, automated CI/CD, container registry integration, secure HTTPS access, and application/system health monitoring.

The implementation provides a practical demonstration of modern DevOps deployment and operational practices.

---

**Project:** AccuKnox DevOps Assessment – WiseCow

**Repository:** GitHub – AccuKnox-DevOps-Assessment