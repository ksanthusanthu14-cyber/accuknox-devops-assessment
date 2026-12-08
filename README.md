# AccuKnox DevOps Assessment – WiseCow

A containerized WiseCow application deployed on Kubernetes with Traefik Ingress, TLS security, Docker image automation, and Python health monitoring.

## Project Overview

This project demonstrates:
- Docker containerization
- Kubernetes deployment with two replicas
- Kubernetes Service configuration
- Traefik Ingress with HTTPS/TLS
- GitHub Actions CI/CD
- GitHub Container Registry (GHCR)
- Python system health monitoring
- Python application health monitoring
- Secure handling of TLS certificates and secrets

## Architecture

```text
User
 |
 v
Traefik Ingress
 |
 | HTTPS / TLS
 v
Kubernetes Service
 |
 v
WiseCow Deployment
 |             |
 v             v
Pod 1         Pod 2
 |
 v
WiseCow Application
