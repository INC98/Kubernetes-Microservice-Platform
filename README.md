# Kubernetes Microservice Platform

**A hands-on DevOps project exploring containerization, Kubernetes orchestration, Helm releases, and CI/CD across development and production-like environments.**

This repository contains a demo application with a **Python/Flask backend** and an **NGINX-served frontend**. Both components run as Docker containers in a local Kubernetes cluster built with **Kind**.

The goal is to understand the complete delivery lifecycle: from a commit, through image builds and publication, to environment-specific deployments and operational checks.

> **Scope:** Both environments run in a local Kind cluster. The namespace named `production` is a **production-like lab environment**, not a public, highly available production platform.

## Tech stack

- **Python / Flask:** demo backend and `/api/status` endpoint
- **NGINX:** frontend web server and Ingress controller
- **Docker / Docker Hub:** container images published as `inc98/demo-api` and `inc98/demo-frontend`
- **Kubernetes / Kind:** container orchestration and local cluster
- **Helm 4:** templating, environment values, release management, upgrades and rollbacks
- **GitHub Actions:** build and deployment automation
- **Windows self-hosted runner:** access to the local Kubernetes cluster for deployment jobs


### CI/CD flow

1. A push to `main` triggers `.github/workflows/build.yml`.
2. A GitHub-hosted Ubuntu runner builds backend and frontend Docker images.
3. GitHub Actions publishes images to Docker Hub under `latest` and commit-SHA tags.
4. A Windows self-hosted runner executes `helm upgrade --install` against the local Kind cluster.
5. Development deploys automatically. Production is triggered manually from GitHub Actions and requires an environment approval.
6. Helm renders Kubernetes manifests from the same Chart with environment-specific values; Kubernetes runs the resulting workloads.

### Kubernetes resources

- **Backend Deployment**: Flask API pods, configured with a ConfigMap and an existing Kubernetes Secret.
- **Frontend Deployment**: NGINX frontend pods.
- **Services**: route traffic to the appropriate pods.
- **Ingress**: exposes frontend and API routes through the Ingress controller.
- **Health probes**: the backend uses readiness and liveness HTTP checks against `/api/status`.

### Environments

| Setting | Development | Production-like lab |
| --- | --- | --- |
| Namespace | `helm-dev` | `production` |
| Helm release | `plataforma-dev` | `plataforma-prod` |
| Backend replicas | 2 | 4 |
| Frontend replicas | 1 | 3 |
| Deployment trigger | Push to `main` | Manual `workflow_dispatch` |
| Approval | Not required | Required reviewers |
| Main values file | `values-dev.yml` | `values-prod.yml` |

## Repository layout

```text
backend/                              # Flask application + Dockerfile
frontend/                             # Frontend + Dockerfile
helm/microservice-platform/
  Chart.yaml                          # Chart metadata
  values.yaml                         # Chart defaults
  values-dev.yml                      # Development configuration
  values-helm-dev.yml                 # Additional local development overrides
  values-prod.yml                     # Production-like configuration
  templates/                          # Templated Kubernetes resources
.github/workflows/build.yml          # CI/CD workflow
manifests/                            # Legacy learning manifests; not used by CI/CD
```

## Prerequisites

For a local deployment:

- Docker, Kind, `kubectl`, and Helm
- A running Kind cluster accessible through your kubeconfig
- NGINX Ingress Controller if testing hostname-based routing
- Access to the Docker Hub images (or your own alternative images)

For the GitHub Actions pipeline:

- Repository secrets `DOCKER_USERNAME` and `DOCKER_TOKEN`
- A registered **Windows** self-hosted runner with `helm`, `kubectl`, cluster access, and a working Windows PowerShell installation
- GitHub environment `production` configured with required reviewers

## Deploy locally with Helm

Validate the Chart:

```powershell
helm lint ./helm/microservice-platform
```

Create the namespaces (skip if they already exist):

```powershell
kubectl create namespace helm-dev
kubectl create namespace production
```

Create demo Secrets in each namespace, if not already present:

```powershell
kubectl create secret generic demo-api-secret --from-literal=DEMO_TOKEN=demo-only -n helm-dev
kubectl create secret generic demo-api-secret --from-literal=DEMO_TOKEN=demo-only -n production
```

Check `values*.yml` and the templates for the exact Secret name and required keys before running these commands in a modified installation.

Deploy Development:

```powershell
helm upgrade --install plataforma-dev ./helm/microservice-platform `
  -f ./helm/microservice-platform/values-dev.yml `
  -f ./helm/microservice-platform/values-helm-dev.yml `
  -n helm-dev --wait --timeout 5m
```

Deploy the production-like lab environment:

```powershell
helm upgrade --install plataforma-prod ./helm/microservice-platform `
  -f ./helm/microservice-platform/values-prod.yml `
  -n production --wait --timeout 5m
```

> The CI/CD pipeline also overrides the backend and frontend image tags with the commit SHA. The local commands above use the tags defined in the values files.

## Verify deployments

```powershell
helm list -n helm-dev
helm list -n production
kubectl get pods -n helm-dev
kubectl get pods -n production
kubectl rollout status deployment/demo-api -n helm-dev
```

To test the production-like backend locally, open one terminal:

```powershell
kubectl port-forward -n production service/demo-api-service 8081:80
```

Then open another PowerShell terminal:

```powershell
Invoke-RestMethod http://localhost:8081/api/status
```

The response includes the application name, environment, pod hostname and status. Use `helm-dev` and another free local port to test Development.

## Release management and reliability

- **Environment-based values:** the same Chart is reused with different configurations.
- **Versioned images:** CI tags images with each commit SHA for traceability.
- **Readiness probes:** prevent unready backend pods from receiving normal Service traffic.
- **Liveness probes:** provide a way to detect and restart unresponsive backend containers.
- **Helm release history:** enables inspection, upgrades, and manual rollbacks.
- **Automatic rollback option:** `--rollback-on-failure` is configured for pipeline upgrades to attempt recovery of the last successful release if an upgrade fails. **This behavior was configured but not tested with an intentionally failed deployment.**
- **Production approval:** the GitHub Actions production job is gated by a configured environment reviewer.

```powershell
helm history plataforma-dev -n helm-dev
helm status plataforma-prod -n production
kubectl describe deployment demo-api -n helm-dev
```