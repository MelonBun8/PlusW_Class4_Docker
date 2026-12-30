# PlusW_Class4_Docker

### Steps Taken:

#### Launch an AWS EC2 instance

- I first used the same EC2 instance I'd used for Assignment 3 (had sudo apt update etc. all done and ready to use)
- I ssh-ed into the instance. (ssh -i <key.pem> ubuntu@<ip>)
- cat /etc/os-release to check version (worked, 26.04 (LTS))
- stopped previously running nginx instance with sudo systemctl stop nginx

#### Install Docker

- I installed latest changes then docker using: sudo apt update && sudo apt install docker.io -y
- sudo systemctl start docker && sudo systemctl enable docker (OR you could do sudo systemctl enable --now docker)
- docker --version
- sudo systemctl is-active docker
- Then, to allow me to use docker commands without sudo I ran the below commands (add me to the docker group, change current terminal group to docker to not have to relogin, and check docker command)
  -- sudo usermod -aG docker $USER
  -- newgrp docker
  -- docker ps

#### Practice basic Docker commands

- docker pull hello-world
- docker images
- docker run hello-world
- docker ps
- docker ps -a
- docker info

#### Manage the container lifecycle

Below commands let me create the container, stop, start, restart it, enter and explore it, and lastly remove the image.

- docker run -dit --name docker-lab ubuntu:24.04 bash
- docker exec -it docker-lab bash (this lets me enter the container)
- docker stop docker-lab
- docker restart docker-lab
- docker images
- docker stop ubuntu-lab
- docker rm ubuntu-lab (removes container so docker ps -a doesn't show)
- docker rmi ubuntu:24.04 (removes image)

#### Run an Nginx Docker container

- docker pull nginx latest
- docker run -d --name nginx-server -p 80:80 nginx:latest (-d runs in the background; --name assigns a name; -p 80:80 maps host port 80 to container port 80)

#### Inspect and troubleshoot Nginx

- docker logs nginx-server
- docker inspect nginx-server
- docker stats --no-stream nginx-server
- docker exec -it nginx-server sh
- curl -I http://localhost

#### Deploy a custom HTML website

mkdir -p ~/nginx-website

- cd ~/nginx-website
- ` bash
  cat > index.html <<'EOF'
  
  <!DOCTYPE html>
  
  <html>
  <head>
  <title>DevOps Docker Lab</title>
  </head>
  <body>
  <h1>Welcome to DevOps Lab</h1>
  <h2>Docker Practical Lab</h2>
  <p>My first website deployed using Docker on AWS EC2.</p>
  </body>
  </html>
  `
  
- ensure other nginx containers are stopped and removed (docker stop, docker rm)
- docker run -d --name saad-website -p 80:80 -v "$(pwd)/index.html:/usr/share/nginx/html/index.html:ro" nginx:latest (launching with proper docker volume)
  (-v mounts file to volume. :ro makes it a read only mount)

#### Create a Python Flask application

- sudo apt update && sudo apt install python3 python3-pip python3-venv -y
- python3 --version
- mkdir ~/flask-app
- cd flask-app
- python3 -m venv venv
- source /venv/bin/activate
- pip install flask
- ` bash
  cat > app.py <<'EOF' `
  ` python 
  from flask import Flask
  app = Flask(__name__)
  @app.route("/")
  def home():
  return "Welcome to DevOps Docker Lab!"
  @app.route("/about")
  def about():
  return "My first Flask application on AWS EC2."
  if __name__ == "__main__":
  app.run(host="0.0.0.0", port=5000)
  EOF `
- pip freeze > requirements.txt

( My git hist was very chaotic, storing AI-optimized one for later learning and remembrance )

# ==========================================

# CLEAN FLASK + GIT SETUP CHEATSHEET

# ==========================================

# 1. Create .gitignore BEFORE your first commit

echo "venv/" >> .gitignore
echo "__pycache__/" >> .gitignore
echo "*.pyc" >> .gitignore
echo ".env" >> .gitignore

# 2. Initialize repo on 'main' and commit cleanly

git init -b main
git add .
git status # Confirm venv/ is NOT listed
git commit -m "initial flask setup without venv"

# 3. Connect ONE remote (origin) and verify

git remote add origin https://github.com/MelonBun8/PlusW_Class4_Docker.git
git remote -v

# 4. Push (use SSH key or GitHub PAT, never your account password)

git push -u origin main

==========================================
GIT INFO (FOR FUTURE REFERENCE)
==========================================

- Undo the VERY FIRST commit (when HEAD~1 fails)
  git update-ref -d refs/heads/master
  
- Untrack venv/ without deleting it from your folder
  git rm -r --cached --ignore-unmatch venv/
  
- Rename local branch from master to main
  git branch -M main
  
- Merge a local init with an existing GitHub repo
  git pull origin main --allow-unrelated-histories
  
- Pick ONE pull strategy and leave it alone
  git config --global pull.rebase false
  

BACK TO CODE: 
After joining up the assign 3 code with my assign 4 app, I resume my task

#### Create a Dockerfile and build an image

- FIrst I create the dockerfile
  cd ~/flask-app
  cat > Dockerfile <<'EOF'
  FROM python:3.12-slim
  WORKDIR /app
  COPY requirements.txt .
  RUN pip install --no-cache-dir -r requirements.txt
  COPY app.py .
  EXPOSE 5000
  CMD ["python", "app.py"]
  EOF
  
- Then build dockerignore
  cat > .dockerignore <<'EOF'
  venv/
  __pycache__/
  *.pyc
  .git/
  EOF
  
- Next build image: docker build -t flask-app:v1 .
  

(actually above DOckerfile is faulty for my project so new one below):
(I run project with gunicorn: gunicorn --bind 0.0.0.0:5000 --workers 2 app:app)

#### Deploy Flask on AWS EC2

- docker run -d --name flask-container -p 5000:5000 flask-app:v1
- docker ps and docker logs flask-container

Then I lastly setup v2 by doing docker stop, docker rm, docker rmi, changing the app.py, then docker build -t flask-app:v2 . , and docker run -d --name flask-container -p 5000:5000 flask-app:v1
