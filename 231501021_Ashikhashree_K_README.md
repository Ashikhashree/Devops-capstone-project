### Q1 – Jira Project Setup

- Created Scrum project: **Hello DevOps**
- Created epic: **Deploy Python hello app**
- Created stories for Docker, Docker Compose, Kubernetes, Ansible and Jenkins.
- Added descriptions, acceptance criteria, priorities and story points.
- Created and started Sprint 1.

**Screenshots:**

![Jira Backlog](screenshots/q1-backlog.png)

![Active Sprint Start](screenshots/q1-board-start.png)

![Active Sprint End](screenshots/q1-board-end.png)

### Q2 – Docker Basics

Commands used:

```bash
docker run -d --name web-test -p 8081:80 nginx:alpine
docker ps
docker logs web-test
docker exec -it web-test sh
hostname
docker inspect web-test
docker stop web-test
docker start web-test
docker rm -f web-test  
```

Explanation
In this task, I ran an Nginx container using the nginx:alpine image and mapped port 8081 on my system to port 80 inside the container. I used docker ps to check whether the container was running and docker logs to view its output.

I also entered the container using docker exec and checked its hostname. With docker inspect, I viewed the container details. Finally, I practised stopping, starting and removing the container.

**Screenshots:**

![Screenshot 1](screenshots/q2-1.png)

![Screenshot 2](screenshots/q2-2.png)

![Screenshot 2](screenshots/q2-02-nginx-browser.png)

![Screenshot 3](screenshots/q2-3.png)

![Screenshot 4](screenshots/q2-4.png)

![Screenshot 5](screenshots/q2-5.png)

![Screenshot 6](screenshots/q2-6.png)

![Screenshot 7](screenshots/q2-7.png)

### Q3 – Docker Image Pull

**Commands used:**

```bash
docker pull python:3.12-slim
docker pull nginx:alpine
docker images
docker image inspect python:3.12-slim --format='{{.Size}}'
docker image inspect nginx:alpine --format='{{.Size}}'
docker image inspect python:3.12-slim --format='{{index .RepoDigests 0}}'
docker pull "$(docker image inspect python:3.12-slim --format='{{index .RepoDigests 0}}')"
docker pull python:3.12
docker images python 
```

**Explanation:Why using the latest tag in production is risky.**

I pulled the Python and Nginx images from Docker Hub, listed them locally with docker images, and checked their sizes and digests using docker image inspect. Pulling by a specific digest or using a fixed version tag instead of latest prevents unexpected updates and keeps production deployments consistent.

**Screenshots:**

![Screenshot 1](screenshots/q3-1.png)

![Screenshot 2](screenshots/q3-2.png)

### Q4 – Docker Image Creation

**Commands used:**

```bash
mkdir -p app
docker build -t hello-app:v1 .
docker run -d --name hello-v1 -p 5000:5000 hello-app:v1
curl http://localhost:5000
docker ps
docker logs hello-v1
docker build -t hello-app:v2 .
docker images hello-app
docker login -u ashikhashree22
docker tag hello-app:v1 ashikhashree22/hello-app:v1
docker tag hello-app:v2 ashikhashree22/hello-app:v2
docker push ashikhashree22/hello-app:v1
docker push ashikhashree22/hello-app:v2 
```

**Screenshots:**

![Screenshot 1](screenshots/q4-1.png)

![Screenshot 2](screenshots/q4-2.png)

![Screenshot 3](screenshots/q4-3.png)

### Q5 – Docker Volumes

**Commands used:**

```bash
docker volume create hello-data
docker volume inspect hello-data
docker run -d --name volume-test -p 5001:5000 -v hello-data:/data hello-app:v2

curl http://localhost:5001
docker rm -f volume-test
docker run -d --name volume-test -p 5001:5000 -v hello-data:/data hello-app:v2
curl http://localhost:5001

echo "Bind mount test" > bind-test.txt
docker run --rm -v "$(pwd)":/project python:3.12-slim cat /project/bind-test.txt
```

**Explanation:**

I created a named volume called hello-data and attached it to the container at /data. I accessed the application, removed the container and created it again with the same volume. The volume keeps the application data even when the container is removed.

I also tried a bind mount by sharing my current project directory with a temporary Python container. A named volume is managed by Docker, while a bind mount connects a file or folder from the host system to the container. Bind mounts are useful when working with project files during development.

**Screenshots:**

![Screenshot 1](screenshots/q5-1.png)

### Q6 – Docker Networking

**Commands used:**

```bash
docker network create --driver bridge hello-net
docker network ls
docker network inspect hello-net

docker run -d --name web1 --network hello-net hello-app:v2
docker run --rm --name web2 --network hello-net python:3.12-slim python -c "import urllib.request; print(urllib.request.urlopen('http://web1:5000').read().decode())"

docker run -d --name web1-default hello-app:v2
docker run --rm --name web2-default python:3.12-slim python -c "import urllib.request; print(urllib.request.urlopen('http://web1-default:5000').read().decode())"

docker run -d --name web2 --network hello-net hello-app:v2
docker network inspect hello-net

docker rm -f web1 web2 web1-default
```

**Explanation:**

1. I created a custom bridge network named hello-net and connected multiple containers to it.
2. I tested communication between containers using their container names instead of IP addresses.
3. I compared communication in the custom bridge network with the default bridge network.
4. I used docker network inspect to check the connected containers and their network details.

**Screenshots:**

![Screenshot 1](screenshots/q6-1.png)
![Screenshot 2](screenshots/q6-2.png)
![Screenshot 3](screenshots/q6-3.png)
![Screenshot 4](screenshots/q6-4.png)
![Screenshot 5](screenshots/q6-5.png)
![Screenshot 6](screenshots/q6-6.png)

### Q7 – Docker Compose

**Commands used:**

```bash
docker compose up -d --build
docker compose ps
docker compose logs
curl http://localhost:5000
curl http://localhost:5003
docker compose down
```

**Explanation:**

1. I created a Docker Compose configuration to run two application services using the same Dockerfile.
2. I mapped the services to different ports and configured a shared named volume and custom bridge network.
3. I used environment variables and health checks to manage the application configuration and service startup.
4. I used docker compose up, ps, logs and down to manage and monitor the services.

**Screenshots:**

![Screenshot 1](screenshots/q7-1.png)
![Screenshot 2](screenshots/q7-2.png)

### Q8 – Kubernetes on Minikube

**Commands used:**

```bash
minikube start --driver=docker
kubectl cluster-info
kubectl get nodes
kubectl get pods -A
kubectl create namespace capstone
kubectl get namespaces
minikube image load hello-app:v2
minikube image ls | grep hello-app
```

**Kubernetes components:**

1. I started a local Kubernetes cluster using Minikube with Docker as the driver.
2. I used kubectl commands to check the cluster information, nodes and running Pods.
3. I created a separate namespace named capstone to organise the project resources.
4. I loaded my Docker application image into Minikube so that Kubernetes could use it.

**Screenshots:**

![Screenshot 1](screenshots/q8-1.png)
![Screenshot 2](screenshots/q8-2.png)

### Q9 – Kubernetes Containers

**Files created:**
- `kubernetes/deployment.yaml`
- `kubernetes/service.yaml`

**Commands used:**

```bash
kubectl apply -f kubernetes/deployment.yaml
kubectl get deployments -n capstone
kubectl get pods -n capstone
kubectl apply -f kubernetes/service.yaml
kubectl get services -n capstone
minikube service hello-service -n capstone
kubectl scale deployment hello-deployment --replicas=4 -n capstone
kubectl delete pod <pod-name> -n capstone
kubectl get pods -n capstone
docker build -t hello-app:v3 .
minikube image load hello-app:v3
kubectl set image deployment/hello-deployment hello-app=hello-app:v3 -n capstone
kubectl rollout status deployment/hello-deployment -n capstone
kubectl rollout history deployment/hello-deployment -n capstone
kubectl rollout undo deployment/hello-deployment -n capstone
```

**Key concepts:**
1. I created a Kubernetes Deployment and Service to run and access my Python Hello application.
2. I configured multiple replicas, resource requests, limits and health probes for the application.
3. I scaled the Deployment to four replicas and deleted a Pod to check whether Kubernetes would automatically replace it.
4. I updated the application image, checked the rollout history and performed a rollback to the previous version.

**Screenshots:**

![Screenshot 1](screenshots/q9-1.png)
![Screenshot 2](screenshots/q9-2.png)
![Screenshot 3](screenshots/q9-3.png)
![Screenshot 4](screenshots/q9-4.png)
![Screenshot 5](screenshots/q9-5.png)
![Screenshot 6](screenshots/q9-6.png)

### Q10 – Kubernetes Volume

**Files created:**
- `kubernetes/pvc.yaml`
- `kubernetes/deployment.yaml`
- `kubernetes/app-config.txt`

**Commands used:**

```bash
kubectl apply -f kubernetes/pvc.yaml
kubectl get pv
kubectl get pvc -n capstone
kubectl apply -f kubernetes/deployment.yaml
kubectl get pods -n capstone
kubectl delete pod <pod-name> -n capstone
kubectl create configmap hello-config --from-file=kubernetes/app-config.txt -n capstone
kubectl get configmap -n capstone
kubectl exec -n capstone deployment/hello-deployment -- cat /config/app-config.txt
kubectl get pv,pvc -n capstone
```

**Key concepts:**
1. I created a PersistentVolumeClaim (PVC) and mounted the storage inside the application Pod to store visit-count data.
2. I deleted and recreated a Pod to check whether the stored data was retained.
3. I created a ConfigMap from an application configuration file and mounted it inside the container as read-only.
4. I learned the difference between emptyDir and PVC. An emptyDir is removed when its Pod is removed, while persistent storage can retain data beyond the life of an individual Pod.

**Screenshots:**

![Screenshot 1](screenshots/q10-1.png)
![Screenshot 2](screenshots/q10-2.png)
![Screenshot 3](screenshots/q10-3.png)
![Screenshot 4](screenshots/q10-4.png)

### Q11 – Ansible Playbook

**Files created:**
- `ansible/inventory`
- `ansible/deploy.yml`

**Commands used:**
```bash
ansible --version
ansible -i ansible/inventory local -m ping
ansible-galaxy collection install community.docker
ansible-playbook -i ansible/inventory ansible/deploy.yml --syntax-check
ansible-playbook -i ansible/inventory ansible/deploy.yml
docker ps
curl http://localhost:5002
ansible-playbook -i ansible/inventory ansible/deploy.yml
```

**Key concepts:**
1. I configured my local machine in the Ansible inventory and checked the connection using the ping module.
2. I created a playbook using variables to manage the Docker image, application files and container configuration.
3. The playbook builds the Docker image, deploys the application on port 5002 and checks its response using the URI module.
4. I ran the playbook again to check idempotency and understand how Ansible avoids unnecessary changes.

**Screenshots:**

![Screenshot 1](screenshots/q11-1.png)
![Screenshot 2](screenshots/q11-2.png)
![Screenshot 3](screenshots/q11-3.png)

## Q12 – Jenkins Pipeline for Python Hello App

### Objective
Automate the setup, testing, deployment and verification of the Python Flask application using a Jenkins Declarative Pipeline.

### Files Created
- `Jenkinsfile`
- `test_app.py`

### Pipeline Stages
1. I installed the required Python packages inside the Jenkins container and created a test file to check the application's home route.
2. I created a Declarative Pipeline with five stages: Checkout, Setup, Test, Deploy and Verify.
3. I connected the Jenkins Pipeline job to my GitHub repository and ran the job to automate testing and deployment.
4. I updated the application greeting, pushed the changes to GitHub and ran the pipeline again. All five stages completed successfully, and I verified the updated application on port 5001.

### Commands
```bash
docker exec -u root -it jenkins bash
apt update
apt install -y python3-venv python3-pip
exit

git add Jenkinsfile test_app.py app/
git commit -m "HD-9: Add Jenkins pipeline and application test"
git push

git add app/app.py
git commit -m "HD-9: Update application greeting"
git push
```

### Screenshots

![Screenshot 1](screenshots/q12-1.png)

![Screenshot 2](screenshots/q12-2.png)

![Screenshot 3](screenshots/q12-3.png)

![Screenshot 4](screenshots/q12-4.png)

![Screenshot 5](screenshots/q12-5.png)

![Screenshot 6](screenshots/q12-6.png)

### Result
Successfully implemented and executed a Jenkins Declarative Pipeline. All five stages completed successfully, the pytest test passed, and the updated Flask application was verified on port 5001.
