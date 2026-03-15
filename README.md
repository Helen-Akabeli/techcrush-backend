# CIA-BACKEND-TODO 🚀
**Capstone Project: Cloud Infrastructure and Automation**

This repository contains a containerized **3-Tier Django REST API** integrated with a **PostgreSQL** database. It features a fully automated CI/CD pipeline using **GitHub Actions** and **Ansible** for deployment to **AWS EC2**.

---

## 🛠 Tech Stack
* **Backend:** Django 5.x, Django REST Framework (DRF)
* **Database:** PostgreSQL (Dockerized)
* **API Documentation:** drf-spectacular (OpenAPI 3.0 / Redoc)
* **Containerization:** Docker & Docker Compose
* **CI/CD:** GitHub Actions
* **Configuration Management:** Ansible
* **Cloud Hosting:** AWS EC2 (Ubuntu 22.04 LTS)

---

## 🏃 Local Development (Manual Setup)
If you wish to run the application without Docker:

1.  **Clone the Repository:**
    ```bash
    git clone https://github.com/jamesadewara/CIA-BACKEND-TODO.git
    cd CIA-BACKEND-TODO
    ```
    (you will need to change the github url to make it urs once you forked it when we are done)
2.  **Environment Setup:**
    * Create a `.env` file based in the provided template.
    * `python -m venv venv`
    * **Windows:** `venv\Scripts\activate` | **Linux:** `source venv/bin/activate`
3.  **Install Dependencies:**
    ```bash
    pip install -r requirements.txt.
    ```
4.  **Database Migrations:**
    ```bash
    python manage.py makemigrations
    python manage.py migrate
    ```
5.  **Create Superuser:**
    ```bash
    python manage.py createsuperuser
    ```
6.  **Run Server:**
    ```bash
    python manage.py runserver 127.0.0.1:8000
    ```
    * **Admin Dashboard:** `127.0.0.1:8000/ admin`
    * **API Documentation:** `127.0.0.1:8000/api/redoc/`

---

## 🐳 Dockerized Setup (Recommended)
To run the entire 3-tier stack (App + DB) locally with one command:
Visit [Here to download docker for linux](https://docs.docker.com/engine/install/ubuntu/)

1. Set up Docker's apt repository.
```bash
# Add Docker's official GPG key:
sudo apt update
sudo apt install ca-certificates curl
sudo install -m 0755 -d /etc/apt/keyrings
sudo curl -fsSL https://download.docker.com/linux/ubuntu/gpg -o /etc/apt/keyrings/docker.asc
sudo chmod a+r /etc/apt/keyrings/docker.asc

# Add the repository to Apt sources:
sudo tee /etc/apt/sources.list.d/docker.sources <<EOF
Types: deb
URIs: https://download.docker.com/linux/ubuntu
Suites: $(. /etc/os-release && echo "${UBUNTU_CODENAME:-$VERSION_CODENAME}")
Components: stable
Signed-By: /etc/apt/keyrings/docker.asc
EOF

sudo apt update
```

2. Install the Docker packages.
```bash
sudo apt install docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin
```

3. verify that Docker is running
```bash
sudo systemctl status docker
```
if not runing
```bash
sudo systemctl start docker 
```

4. Build the container from the Dockerfile directory
```bash
sudo docker compose up --build
```

5. Run the backend app
```bash
# 1. Create the migrations
docker exec -it <container_name> python manage.py makemigrations #(container name is => todo-backend id :> 331c8b4796f4)

# 2. Apply them to the Postgres DB
docker exec -it <container_name> python manage.py migrate

# 3. Create your admin user
docker exec -it <container_name> python manage.py createsuperuser
```

NOTE:> Do not forget to set DOCKER_USER=<docker_username> from ec2 console