# ☁️ Serverless and Cloud Architectures - ASSIGNMENTFINAL

> รายวิชา: **ENG23 3074 - Serverless and Cloud Architectures**  
> ผู้สอน: Dr. Nuntawut Kaoungku  
> สมาชิก  
1. B6508852 ชัญญาณัฏฐ์ สอดศรี  
2. B6511005 เนตรนภา สารวัน  
3. B6534554 ณิชา นันกระโทก

---

## 🧠 เนื้อหาทั้งหมดที่ได้รับในวิชานี้

- [🔧 Git (ระบบควบคุมเวอร์ชัน)](#-git)
- [🐳 Docker (คอนเทนเนอร์แอป)](#-docker)
- [🧩 Microservices Architecture (แยกบริการย่อย)](#-microservices-architecture)
- [📊 Monitoring (ติดตามและแสดงผล)](#-monitoring)
- [⚓ Docker Swarm (จัดการคลัสเตอร์คอนเทนเนอร์)](#-docker-swarm)
- [🔁 Jenkins (ระบบ CI/CD)](#-jenkins)
- [🌍 Terraform (Infrastructure as Code)](#-terraform)

---

## 🔧 Git

> **"Git is like a time machine for your code."**

### 📌 Git คืออะไร?

- ระบบ Distributed Version Control System (DVCS)
- ทำงานแบบออฟไลน์ได้ ไม่มี single point of failure

### 🔑 แนวคิดสำคัญ

- เก็บข้อมูลแบบ Snapshot
- ใช้ SHA-1 hash ระบุ commit
- สถานะของไฟล์: Modified, Staged, Committed

### 🛠️ คำสั่งพื้นฐาน

\`\`\`bash
git init
git add <filename>
git commit -m "ข้อความ"
git status
git log
\`\`\`

### 🌐 การทำงานร่วมกับ Remote

\`\`\`bash
git clone <repo_url>
git push origin main
git pull origin main
\`\`\`

### 🌿 การทำงานกับ Branch

\`\`\`bash
git branch feature-1
git checkout feature-1
git merge feature-1
\`\`\`

---

## 🐳 Docker

> **"Build once, run anywhere."**

### 📌 Docker คืออะไร?

- แพลตฟอร์มสำหรับการสร้างและรันแอปในรูปแบบ Container
- เบา เร็ว เหมือนกันทุกที่

### ⚙️ องค์ประกอบสำคัญ

- Dockerfile, Image, Container, Docker Hub, Docker Compose

### 💡 ข้อดีของ Docker

- เบากว่า VM, deploy เร็ว, scale ง่าย

### 🧪 คำสั่งพื้นฐาน

\`\`\`bash
docker build -t myapp .
docker run -d -p 8080:80 myapp
docker ps
docker stop <container_id>
docker rm <container_id>
docker images
\`\`\`

### 🔄 Docker Compose

\`\`\`yaml
version: '3.8'
services:
  web:
    build: ./web
    ports:
      - "3000:3000"
  api:
    build: ./api
    ports:
      - "5000:5000"
    depends_on:
      - db
  db:
    image: postgres
    environment:
      POSTGRES_USER: user
      POSTGRES_PASSWORD: pass
    volumes:
      - pgdata:/var/lib/postgresql/data

volumes:
  pgdata:
\`\`\`

\`\`\`bash
docker-compose up -d
docker-compose down
docker-compose logs api
\`\`\`

---

## 🧩 Microservices Architecture

> **"Divide and conquer your software."**

### 📌 Microservices คืออะไร?

- การแยกแอปเป็นบริการย่อย
- พัฒนาและ deploy แยกกันได้

### 🔑 คุณลักษณะสำคัญ

- Independently Deployable
- Decentralized Data
- Technology Agnostic
- Built Around Business Capabilities

### ✅ ข้อดีของ Microservices

- scale เฉพาะ service ได้
- fault isolation ดี
- เหมาะกับทีมหลายทีม

### 🔗 การสื่อสารระหว่าง service

- REST, gRPC, RabbitMQ, Kafka

### 🧰 เทคโนโลยีที่เกี่ยวข้อง

| ประเภท | เครื่องมือ |
|--------|-------------|
| API Gateway | Kong, Nginx |
| Service Discovery | Consul, Eureka |
| Container | Docker, Kubernetes |
| Messaging | RabbitMQ, Kafka |
| Monitoring | Prometheus, Grafana |
| Logging | ELK Stack, Loki |

---

## 📊 Monitoring

> **"Observe everything, alert only when necessary."**

### 📌 Prometheus

- ดึง metrics → เก็บใน Time Series DB → Query ด้วย PromQL
- ใช้ Exporter แปลงข้อมูล
- ใช้ Alertmanager แจ้งเตือน

### 📈 การแสดงผลด้วย Grafana

- ดึงข้อมูลจาก Prometheus มาแสดงผล
- สร้าง dashboard และ alert ได้

---

## ⚓ Docker Swarm

> **"Deploy without downtime."**

### 📌 Docker Swarm คืออะไร?

- ระบบจัดการ container แบบ cluster
- รองรับ high availability

### 🔑 องค์ประกอบของ Swarm

- Node: Manager / Worker
- Service, Task, Overlay Network, TLS

---

## 🔁 Jenkins

> **"Automate your build, test, and deployment."**

### 📌 Jenkins คืออะไร?

- เครื่องมือ CI/CD ยอดนิยม
- ทำงานอัตโนมัติตั้งแต่ build จนถึง deploy

### 🔄 Jenkins Flow

1. Developer push code
2. Webhook → Jenkins
3. Jenkins run job (Clone → Test → Build → Deploy)

### ⚙️ องค์ประกอบสำคัญ

- Jobs, Pipelines, Agents, Plugins

### 🧱 ประเภทของ Pipeline

- Declarative: Syntax ชัดเจน
- Scripted: เขียนด้วย Groovy

\`\`\`groovy
pipeline {
  agent any
  stages {
    stage('Build') {
      steps { echo 'Building...' }
    }
    stage('Test') {
      steps { echo 'Testing...' }
    }
    stage('Deploy') {
      steps { echo 'Deploying...' }
    }
  }
}
\`\`\`

---

## 🌍 Terraform

> **"Write infrastructure as code."**

### 📌 Terraform คืออะไร?

- IaC tool สำหรับจัดการ infrastructure ด้วยโค้ด

### 💡 จุดเด่น

- Declarative Syntax
- Multi-cloud
- ใช้ state file

### 🔁 Workflow

| ขั้นตอน | คำอธิบาย |
|--------|-----------|
| Write | เขียนไฟล์ .tf |
| Init | โหลด provider |
| Plan | จำลองผล |
| Apply | สร้าง resource |
| Destroy | ลบ resource |

### 🧪 ตัวอย่าง

\`\`\`hcl
provider "aws" {
  region = "us-west-2"
}

resource "aws_instance" "web" {
  ami           = "ami-123456"
  instance_type = "t2.micro"
}
\`\`\`

### 📦 Modules

\`\`\`hcl
module "network" {
  source = "./modules/network"
  vpc_id = "vpc-123456"
}
\`\`\`

---

## 🌟 Student Feedback

### B6508852 ชัญญาณัฏฐ์ สอดศรี

✅ *"ภาพรวมโครงสร้างชัดเจนขึ้น ประทับใจคำแนะนำของอาจารย์ที่ละเอียด"*

🛠 *"ช่วงต้นเรียนยาก เข้าใจจริงตอนทำ assignment หลัง ๆ"*

---

### B6511005 เนตรนภา สารวัน

✅ *"ได้มุมมองใหม่เรื่อง cloud, อธิบายเข้าใจง่าย มีตัวอย่างจริง"*

🛠 *"อยากให้มีคำอธิบายละเอียดขึ้นใน workshop"*

---

### B6534554 ณิชา นันกระโทก

✅ *"ได้ลองทำจริง ประยุกต์ใช้กับ Git, Docker, Jenkins ได้จริง"*

🛠 *"ปรับการสอนให้มีขั้นตอนและการวัดผลชัดเจนขึ้น"*
