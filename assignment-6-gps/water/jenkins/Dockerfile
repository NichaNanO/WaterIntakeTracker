FROM jenkins/jenkins:lts

USER root

# ติดตั้ง Docker CLI ใน Jenkins container เพื่อสั่งงาน docker ได้
RUN apt-get update && \
    apt-get install -y docker.io docker-compose git && \
    usermod -aG docker jenkins

USER jenkins
