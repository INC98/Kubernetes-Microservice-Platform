# Kubernetes Microservice Platform

A Kubernetes-based microservice platform that demonstrates how frontend and backend applications can be deployed, exposed, configured and managed inside a Kubernetes cluster.

The project includes containerized applications, Deployments, Services, Ingress routing, ConfigMaps, Secrets and namespace isolation.

---

## Architecture

```text
Namespace: development

├── frontend
│   ├── Deployment
│   ├── ReplicaSet
│   ├── Pods
│   └── Service
│
├── backend
│   ├── Deployment
│   ├── ReplicaSet
│   ├── Pods
│   └── Service
│
├── ConfigMap
│
├── Secret
│
└── Ingress
     ├── /
     │   └── frontend-service
     │
     └── /api
         └── demo-api-service
```

---

## Components

### Frontend

A lightweight web application served through NGINX.

### Backend

A Flask-based API exposing application status information.

### ConfigMap

Used to manage non-sensitive application configuration.

### Secret

Used to store sensitive values such as credentials and application secrets.

### Ingress

Handles HTTP routing between frontend and backend services.

---

## Kubernetes Concepts Demonstrated

- Namespaces
- Deployments
- ReplicaSets
- Pods
- Services
- Labels & Selectors
- ConfigMaps
- Secrets
- Ingress
- Rolling Updates

---

## Containerization

Both applications are containerized using Docker.

### Backend Image

```text
demo-api:v2
```

### Frontend Image

```text
demo-frontend:v1
```

---

## Deployment Flow

```text
Source Code
    │
    ▼
Docker Build
    │
    ▼
Container Image
    │
    ▼
Kubernetes Deployment
    │
    ▼
Pods
    │
    ▼
Service
    │
    ▼
Ingress
```

---

## Technologies

- Kubernetes
- Docker
- NGINX
- Flask
- Kind (Kubernetes in Docker)

---

## Project Goals

- Deploy containerized applications in Kubernetes
- Understand application lifecycle management
- Implement service discovery and routing
- Manage configuration and secrets
- Explore Kubernetes networking concepts
- Practice Infrastructure and Platform Engineering fundamentals
