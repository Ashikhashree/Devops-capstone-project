### Q1 – Jira Project Setup

- Created Scrum project: **Hello DevOps**
- Created epic: **Deploy Python hello app**
- Created stories for Docker, Docker Compose, Kubernetes, Ansible and Jenkins.
- Added descriptions, acceptance criteria, priorities and story points.
- Created and started Sprint 1.

#### Jira Backlog
![Jira Backlog](screenshots/q1-backlog.png)

#### Active Sprint at Start
![Active Sprint Start](screenshots/q1-board-start.png)

### Q2 – Docker Basics

**Commands used:**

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

**Screenshots:**

![Screenshot 1](screenshots/q2-1.png)

![Screenshot 2](screenshots/q2-2.png)

![Screenshot 3](screenshots/q2-3.png)

![Screenshot 4](screenshots/q2-4.png)

![Screenshot 5](screenshots/q2-5.png)

![Screenshot 6](screenshots/q2-6.png)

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

**Explanation:Why using the latest tag in production is risky.**

Using the `latest` tag in production is risky because it may point to a newer image version whenever updated. This can introduce unexpected changes, compatibility issues or bugs. Using a specific version tag or digest ensures consistent and predictable deployments.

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

- Named volume: Docker-managed storage used to persist application data even after container removal.
- Bind mount: Maps a host file or directory into a container, useful for development.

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

- **Custom bridge:** Containers can communicate using container names through automatic DNS resolution.
- **Default bridge:** Container names do not automatically resolve through DNS.
- `docker network inspect` displays the connected containers and their IP addresses.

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

- Created two services, `web1` and `web2`, using the same Dockerfile.
- Published services on ports 5000 and 5003.
- Used a shared named volume and custom bridge network.
- Configured the greeting using a `.env` file.
- Added a health check to `web1`.
- Configured `web2` to wait until `web1` becomes healthy.
- Used `docker compose down` to remove containers without deleting the volume.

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

- **API Server:** Receives and processes requests to the Kubernetes cluster.
- **Scheduler:** Selects a suitable node for newly created Pods.
- **etcd:** Stores cluster configuration and state data.
- **Kubelet:** Ensures containers in Pods run as instructed on each node.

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
- Created a Deployment with two replicas.
- Configured CPU and memory requests and limits.
- Added readiness and liveness probes.
- Both probes access `/`, which increases the application visit count.
- Exposed the application using a NodePort Service.
- Scaled the deployment to four replicas.
- Deleted a Pod and verified automatic replacement.
- Performed a rolling update from v2 to v3 and rolled back to v2.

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
- Created a 1 GiB PersistentVolumeClaim.
- Mounted persistent storage at `/data`.
- Verified that visit count survives Pod deletion and recreation.
- Created a ConfigMap containing a text file.
- Mounted the ConfigMap read-only at `/config`.
- Compared emptyDir and PersistentVolumeClaim.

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
- Configured localhost using Ansible inventory.
- Used variables for Docker image name, tag and port.
- Created an application directory and copied application files.
- Built a Docker image and deployed the container on port `5002`.
- Used the URI module to verify HTTP status `200` with retries.
- Executed the playbook twice to check idempotency.

**Screenshots:**

![Screenshot 1](screenshots/q11-1.png)
![Screenshot 2](screenshots/q11-2.png)
![Screenshot 3](screenshots/q11-3.png)

