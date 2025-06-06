
# ☁️ Serverless and Cloud Architectures - ASSIGNMENTFINAL

> รายวิชา: **ENG23 3074 - Serverless and Cloud Architectures**  
> ผู้สอน: Dr. Nuntawut Kaoungku
>
> สมาชิก
>
> 1 B6508852 ชัญญาณัฏฐ์ สอดศรี
>
> 2 B6511005 เนตรนภา สารวัน
>
> 3 B6534554 ณิชา นันกระโทก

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
Git เป็นระบบ Distributed Version Control System (DVCS)  
ช่วยติดตามการเปลี่ยนแปลงของโค้ด ทำงานแบบออฟไลน์ได้ ไม่มี single point of failure

### 🔑 แนวคิดสำคัญ
- เก็บข้อมูลแบบ Snapshot (ไม่ใช่ diff)
- ใช้ SHA-1 hash ระบุ commit
- แบ่งสถานะของไฟล์เป็น 3 อย่าง: Modified, Staged, Committed

### 🛠️ คำสั่งพื้นฐาน
```bash
git init                   # เริ่มต้น Git repo
git add <filename>         # เพิ่มไฟล์เข้า staging area
git commit -m "ข้อความ"    # บันทึกการเปลี่ยนแปลง
git status                 # ตรวจสอบสถานะ
git log                    # ดูประวัติ commit
```

### 🌐 การทำงานร่วมกับ Remote
```bash
git clone <repo_url>        # ดึง repo จาก GitHub/GitLab
git push origin main        # ส่ง commit ไปยัง remote
git pull origin main        # ดึง commit ล่าสุดจาก remote
```

### 🌿 การทำงานกับ Branch
```bash
git branch feature-1         # สร้าง branch ใหม่
git checkout feature-1       # ย้ายไป branch นั้น
git merge feature-1          # รวม branch เข้ากับ main
```

---

## 🐳 Docker

> **"Build once, run anywhere."**

### 📌 Docker คืออะไร?
Docker เป็นแพลตฟอร์มที่ช่วยให้นักพัฒนาสามารถสร้างและรันแอปในรูปแบบ **Container**  
ซึ่งเป็นสภาพแวดล้อมเบา เร็ว และเหมือนกันทุกที่ที่มี Docker ติดตั้ง

### ⚙️ องค์ประกอบสำคัญ
- **Dockerfile**: คำสั่งสร้าง image
- **Image**: ต้นแบบของ container
- **Container**: แอปรันจริง
- **Docker Hub**: ที่เก็บภาพ image แบบออนไลน์
- **Docker Compose**: เครื่องมือสำหรับจัดการหลาย container

### 💡 ข้อดีของ Docker
- รันได้เหมือนกันในทุกเครื่อง
- เบากว่า VM
- รวดเร็วในการ deploy
- เพิ่ม/ลด scale ได้ง่าย

### 🧪 คำสั่งพื้นฐาน
```bash
docker build -t myapp .            # สร้าง image จาก Dockerfile
docker run -d -p 8080:80 myapp     # รัน container และ map port
docker ps                          # ดู container ที่กำลังรัน
docker stop <container_id>         # หยุด container
docker rm <container_id>           # ลบ container
docker images                      # แสดง image ที่มีในเครื่อง
```

### 🔄 Docker Compose (รันหลาย container)
```yaml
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
```

### 🚀 คำสั่ง Docker Compose
```bash
docker-compose up -d          # รัน container ตาม docker-compose.yml
docker-compose down           # หยุดและลบ container ทั้งหมด
docker-compose logs api       # ดู log ของ service ชื่อ api
```

---

## 🧩 Microservices Architecture

> **"Divide and conquer your software."**

### 📌 Microservices คืออะไร?
Microservices คือการออกแบบระบบโดยแยกแอปเป็นหลาย **บริการย่อย (service)** ที่อิสระต่อกัน  
แต่ละ service รับผิดชอบเพียงหนึ่งฟังก์ชันหลัก และสามารถพัฒนา ทดสอบ และ deploy แยกกันได้

### 🔑 คุณลักษณะสำคัญ
- **Independently Deployable**: deploy แยกกันได้
- **Decentralized Data**: ฐานข้อมูลแยกกัน
- **Technology Agnostic**: ใช้เทคโนโลยีต่างกันได้ในแต่ละ service
- **Built Around Business Capabilities**: จัดโครงสร้างตามโดเมนของธุรกิจ

### ✅ ข้อดีของ Microservices
- สเกลง่าย (scale เฉพาะ service ที่ต้องการ)
- เพิ่มความเร็วในการพัฒนา
- ความเสียหายไม่ลาม (fault isolation)
- เหมาะกับทีมหลายทีม

### 🔗 การสื่อสารระหว่าง service
- **Synchronous**: REST, gRPC
- **Asynchronous**: Message Broker เช่น RabbitMQ, Kafka

### 🧰 เทคโนโลยีที่เกี่ยวข้อง
| ประเภท | เครื่องมือ |
|--------|-------------|
| API Gateway | Kong, Nginx |
| Service Discovery | Consul, Eureka |
| Container | Docker, Kubernetes |
| Messaging | RabbitMQ, Kafka |
| Monitoring | Prometheus, Grafana |
| Logging | ELK Stack, Loki |

### 🎓 กรณีศึกษา: ระบบลงทะเบียนเรียน
| Service | หน้าที่ |
|---------|---------|
| `Student Service` | จัดการข้อมูลนักเรียน |
| `Course Service` | จัดการรายวิชา |
| `Enrollment Service` | จัดการการลงทะเบียนเรียน |

- แต่ละ service มีฐานข้อมูลของตัวเอง  
- สื่อสารกันผ่าน RabbitMQ (asynchronous)

---

## 📊 Monitoring

> Monitoring System: เกี่ยวข้องกับการติดตามและวิเคราะห์สถานะของระบบหรือ service ต่าง ๆ
 - Prometheus Architecture: Prometheus คือระบบ monitoring ที่มีโครงสร้างหลักดังนี้
	- Prometheus Server: ดึงข้อมูล metrics จาก target services
	- Time Series Database: เก็บข้อมูลในรูปแบบ time-series
	- Exporter: ตัวกลางที่แปลงข้อมูลจากระบบอื่นให้ Prometheus เข้าใจได้ (เช่น Node Exporter, RabbitMQ Exporter)
	- Alertmanager: ส่งการแจ้งเตือนเมื่อมีสิ่งผิดปกติ
	- PromQL: ภาษา query ของ Prometheus สำหรับดึงข้อมูลจากฐานข้อมูล

 - Prometheus และ Grafana Monitoring
	- Prometheus ใช้เก็บข้อมูล metrics
	- Grafana ใช้แสดงผลเป็น dashboard ที่สวยงามและเข้าใจง่าย
	- สามารถสร้าง alert และกราฟเพื่อวิเคราะห์แนวโน้มของระบบได้

---

## ⚓ Docker Swarm

> - Zero Downtime Deployment: แนวทางในการอัปเดตหรือปรับปรุงระบบโดยไม่กระทบการให้บริการ ซึ่งจำเป็นมากสำหรับระบบที่ต้องออนไลน์ตลอดเวลา เพราะการหยุดทำงาน (downtime) อาจทำให้สูญเสียรายได้ ความน่าเชื่อถือของลูกค้า และอาจละเมิดข้อตกลง SLA

 - Docker Swarm: เครื่องมือจัดการ container แบบคลัสเตอร์ของ Docker เอง ซึ่งสามารถรวมหลายเครื่องให้ทำงานร่วมกันเป็นระบบเดียว โดยรองรับการทำงานแบบ high availability และ scalable ใช้งานง่ายผ่าน Docker CLI และมีระบบ load balancing และ failover อัตโนมัติ

 - องค์ประกอบสำคัญของ Swarm
    - Node คือเครื่องที่อยู่ใน swarm แบ่งเป็น 2 แบบ:
	  - Manager Node ทำหน้าที่ควบคุมระบบ
	  - Worker Node ทำหน้าที่รัน container
    - Service คือการกำหนดให้ container ทำงาน
    - Task คือ container แต่ละตัวใน swarm

 - ระบบเครือข่ายใน Swarm: ใช้ overlay network เพื่อเชื่อมต่อ container ข้าม node และมีระบบ load balancing อัตโนมัติผ่าน ingress routing พร้อมการเข้ารหัส TLS เพื่อความปลอดภัย

---

## 🔁 Jenkins
Jenkins – เครื่องมือสำหรับ CI/CD
## 🔎 Jenkins คืออะไร?
**Jenkins** เป็นเครื่องมือแบบ *Open Source* สำหรับการทำ **Automation** ซึ่งนิยมใช้ในกระบวนการ **CI/CD (Continuous Integration / Continuous Delivery หรือ Deployment)**

ช่วยให้สามารถ:
- อัตโนมัติการ **build**, **test**, และ **deploy** ซอฟต์แวร์
- ตรวจสอบ **คุณภาพของโค้ด** ได้รวดเร็วและต่อเนื่อง
- สนับสนุนการทำงานแบบ **Agile** และ **DevOps**

## 🛠️ CI/CD คืออะไร?

### Continuous Integration (CI)
- รวมโค้ดจากนักพัฒนาหลายคนเข้า repository หลัก **บ่อย ๆ**
- Jenkins ตรวจจับการ push และ **build/test โดยอัตโนมัติ**
- ตรวจจับ **bug ได้ตั้งแต่ต้นทาง**

### Continuous Delivery / Deployment (CD)
- ขั้นตอนหลังจาก CI
- นำโค้ดที่ผ่าน test แล้ว **deploy อัตโนมัติ** ไปยัง environment ต่าง ๆ (เช่น Staging, Production)

### ✅ ข้อดีของ CI/CD
- ลดเวลาในการส่งมอบระบบ
- ลดความเสี่ยงจาก **human error**
- งานมีคุณภาพสม่ำเสมอ และ **ตรวจสอบได้**
- สนับสนุน **DevOps Culture** และ **Agile Methodology**
- 
## 🔧 เครื่องมือที่ใช้ร่วมกับ Jenkins

| เครื่องมือ        | หน้าที่                                                                 |
|------------------|-----------------------------------------------------------------------|
| **Jenkins**       | ควบคุม pipeline, orchestrate jobs                                   |
| **GitHub/GitLab** | เก็บซอร์สโค้ด และแจ้ง Jenkins ด้วย webhook                        |
| **Docker**        | สร้าง environment แยกต่างหากสำหรับ build/test                      |
| **Ngrok / DevTunnel** | เปิด Jenkins ให้เข้าจากภายนอกได้ผ่าน Localhost                    |
| **Terraform / Ansible** | จัดการ infrastructure หลัง deploy                                |


## 🔄 ขั้นตอนการทำงานของ Jenkins (CI/CD Flow)

```mermaid
graph LR
A[นักพัฒนา Push โค้ด] --> B[GitHub ส่ง Webhook ไป Jenkins]
B --> C[Jenkins เริ่ม Pipeline อัตโนมัติ]
C --> D[Clone Repo]
D --> E[Run Tests]
E --> F[Build Artifact - jar and Docker image]
F --> G[Deploy ไปยัง Server หรือ Cloud]
```

> Jenkins อาจใช้ Docker หรือ VM agent เพื่อรัน jobs

---

## 🧠 แนวคิดหลักของ Jenkins

| แนวคิดหลัก     | ความหมาย                                                                 |
|----------------|--------------------------------------------------------------------------|
| **Jobs**       | งานที่ Jenkins ทำ เช่น build/test/deploy                                 |
| **Pipelines**  | กลุ่มของขั้นตอนที่ทำงานต่อเนื่อง (เขียนด้วย `Jenkinsfile`)             |
| **Agents/Nodes**| เครื่องที่ Jenkins ใช้รัน jobs (local, VM, container)                   |
| **Master**     | ตัวควบคุมกลางของ Jenkins                                                  |
| **Plugins**    | เสริมความสามารถ เช่น Git, Docker, Slack, Email Notification             |


## 🧱 ประเภทของ Jenkins Pipelines

Jenkins Pipeline คือชุดของขั้นตอนการทำงานอัตโนมัติที่เชื่อมโยงกัน ตั้งแต่ **การ build, test, deploy** โดยสามารถกำหนดขั้นตอนเหล่านี้ได้ในรูปแบบ **code** ผ่านไฟล์ `Jenkinsfile` ซึ่งมี 2 รูปแบบหลัก ๆ:

### 1. **Declarative Pipeline**
- Syntax อ่านง่าย
- เหมาะสำหรับงานทั่วไป
- โครงสร้างชัดเจน ใช้ block-based syntax

### 2. **Scripted Pipeline**
- เขียนด้วยภาษา **Groovy**
- เหมาะกับงานซับซ้อน มีเงื่อนไขหรือ logic ยืดหยุ่นสูง
- มีลักษณะคล้ายการเขียนโปรแกรมเต็มรูปแบบ

### 📄 ตัวอย่าง Declarative Pipeline

```groovy
pipeline {
  agent any
  stages {
    stage('Build') {
      steps {
        echo 'Building...'
      }
    }
    stage('Test') {
      steps {
        echo 'Testing...'
      }
    }
    stage('Deploy') {
      steps {
        echo 'Deploying...'
      }
    }
  }
}
```

> 🔍 ไฟล์นี้สามารถนำไปใส่ในโปรเจกต์ Git ที่ Jenkins เชื่อมต่ออยู่ เพื่อให้ Jenkins รัน pipeline โดยอัตโนมัติ


## ⚙️ การติดตั้ง Jenkins

การติดตั้ง Jenkins ด้วย Docker เป็นวิธีที่สะดวกและรวดเร็ว โดยสามารถทำได้ตามขั้นตอนต่อไปนี้:

### 🛠️ ขั้นตอนติดตั้ง

1. 📦 สร้าง `Dockerfile` และ `docker-compose.yml` สำหรับ Jenkins  
2. 🌐 เปิด Jenkins ผ่านเบราว์เซอร์ที่ `http://localhost:8080`  
3. 🔐 ใช้รหัสผ่านจาก container เพื่อ **unlock Jenkins**  
4. 🧩 ติดตั้ง plugin ที่จำเป็น (เช่น Git, Docker, Blue Ocean)  
5. 👤 สร้าง user สำหรับ login  
6. 🧪 ทดสอบ pipeline งานแรกเพื่อให้แน่ใจว่า Jenkins ทำงานได้สมบูรณ์ ✅

---

## 🌍 Terraform

### Terraform – Infrastructure as Code (IaC)

### 🔎 Terraform คืออะไร?
Terraform คือเครื่องมือจัดการโครงสร้างพื้นฐาน (Infrastructure) แบบ **เขียนเป็นโค้ด (IaC)** ซึ่งช่วยให้สามารถ:

- 🛠️ สร้าง/จัดการ/ลบทรัพยากรบน Cloud ด้วยโค้ดที่สามารถใช้กับ Version Control ได้
- ♻️ สร้างโครงสร้างพื้นฐานซ้ำได้ทุกครั้ง
- ❌ ลดความผิดพลาดจากการตั้งค่าด้วยมือ (manual setup)


### 💡 จุดเด่นของ Terraform

- **Declarative Syntax**: กำหนด "สิ่งที่ต้องการ" ไม่ใช่ "วิธีทำ"
- สนับสนุน **Multi-cloud** เช่น AWS, GCP, Azure, Docker
- ทำงานแบบ stateless โดยใช้ **state file** จดจำสถานะล่าสุด
- ทำงานร่วมกับระบบ **CI/CD เช่น Jenkins** ได้ดี


### ✅ ข้อดีของการใช้ Terraform

- บริหารจัดการ Infrastructure ได้แบบ version-controlled (ผ่าน Git)
- ง่ายต่อการ review / audit
- สนับสนุน **Modules** ใช้โค้ดซ้ำในหลายโปรเจกต์
- กำหนด Environment ได้แบบแยกชัดเจน (dev, staging, prod)


### 🔁 Workflow ของ Terraform

| ขั้นตอน | คำอธิบาย |
|---------|-----------|
| **Write** | เขียนไฟล์ `.tf` เพื่อกำหนด resource ที่ต้องการ เช่น instance, network |
| **Init**  | โหลด plugin/provider เช่น AWS |
| **Plan**  | แสดงสิ่งที่จะเกิดขึ้นหาก `apply` |
| **Apply** | สร้าง/อัปเดต resource บน cloud |
| **Destroy** | ลบ resource ทั้งหมด |


### 📄 Syntax พื้นฐานของ Terraform (HCL)

```hcl
provider "aws" {
  region = "us-west-2"
}

resource "aws_instance" "web" {
  ami           = "ami-123456"
  instance_type = "t2.micro"
}
```

---

### 📦 โมดูล (Modules)

Terraform สนับสนุนการแยกโค้ดออกเป็น **module** เพื่อ reuse ได้  
ตัวอย่าง module เช่น `network`, `database`, `compute`

```hcl
module "network" {
  source = "./modules/network"
  vpc_id = "vpc-123456"
}
```



### 🛠️ ตัวอย่างการใช้งาน
ใช้ Terraform สร้าง container nginx ด้วย Docker  
🔗 *terraform-docker-nginx* (project example)


---

## 💡 สิ่งที่ได้เรียนรู้ / ทักษะที่ได้รับ

### 🧠 Git
> - เข้าใจพื้นฐานของระบบ **Version Control**  
> - ใช้งานคำสั่งพื้นฐานของ Git ได้ เช่น `git init`, `git add`, `git commit`, `git push/pull`  
> - เข้าใจสถานะของไฟล์: *Modified, Staged, Committed*  
> - ใช้งาน **branch** และ **merge branch** ได้อย่างถูกต้อง  


### 🐳 Docker
> - สร้างและรัน container ด้วย Docker ได้  
> - เขียน **Dockerfile** และสร้าง **image** เองได้  
> - ใช้ **Docker Compose** จัดการหลาย container ได้ในโปรเจกต์เดียว  
> - เข้าใจองค์ประกอบหลักของ Docker เช่น *Image*, *Container*, *Volume*, *Network*


### 🧩 Microservices Architecture
> - เข้าใจแนวคิดการแยกระบบเป็นบริการย่อย (**Microservice**) ที่แยกกัน deploy และพัฒนาได้  
> - เข้าใจลักษณะของ Microservices เช่น ใช้ฐานข้อมูลแยกกัน, เลือกเทคโนโลยีตามความเหมาะสม  


### 📊 Monitoring (Prometheus & Grafana)
> - ใช้ **Prometheus** รวบรวม metrics และ **Grafana** แสดงผลได้  
> - เข้าใจองค์ประกอบสำคัญ เช่น *Exporter*, *Time Series DB*, *PromQL*, *Alertmanager*  
> - สร้าง **Dashboard** เพื่อมอนิเตอร์ระบบได้อย่างมีประสิทธิภาพ  


### ⚓ Docker Swarm
> - เข้าใจแนวคิดของ **Docker Swarm** และการจัดการ container แบบ **cluster**  


### 🔁 Jenkins (CI/CD)
> - เข้าใจแนวคิดของ **CI/CD** และประโยชน์ของ **Automation**  
> - เขียน Pipeline ด้วย **Jenkinsfile** ได้  
> - ใช้งานร่วมกับเครื่องมืออื่น เช่น **GitHub**, **Docker**


### 🌍 Terraform (Infrastructure as Code)
> - ใช้คำสั่ง `terraform init`, `plan`, `apply`, `destroy` ได้อย่างถูกต้อง  
> - สามารถ **integrate Terraform** เข้ากับ Jenkins หรือ pipeline อื่น ๆ ได้  

---

## 🌟 Student Feedback: 

B6508852 ชัญญาณัฏฐ์ สอดศรี
### ✅ Positive Feedback

> 💬 *"เนื้อหาของรายวิชาครอบคลุมดีมาก หลังจากเรียนจบแล้วสามารถมองเห็น **ภาพรวมของโครงสร้าง** ได้ชัดเจนขึ้น  
จากที่ตอนแรกไม่เข้าใจอะไรเลย ก็เริ่มเข้าใจขึ้นมาก  
อีกหนึ่งสิ่งที่ประทับใจคือ **อาจารย์ให้คำแนะนำอย่างละเอียด** หลาย ๆ ครั้งอาจารย์บอกแบบ step by step เลย"*


### 🛠️ Suggestions for Improvement

> 💭 *"ในตอนแรกที่เรียนห้องโต๊ะเลคเชอร์ รู้สึกว่าไม่ได้อะไรเลย  
ด้วยเนื้อหาที่ถ้าไม่ได้ลองทำจะไม่สามารถเข้าใจได้เลย  
พอเป็นโต๊ะแบบนั้นการเข้าถึงอาจารย์ลำบาก เดินยาก คนเต็มบ่อย  
ทำให้ไม่ค่อยเข้าใจเนื้อหาส่วนพาร์ทกลางภาคเท่าไหร่  
พึ่งมาเข้าใจตอนทำ assignment หลัง ๆ"*


B6511005 เนตรนภา สารวัน
### ✅ Positive Feedback

> 💬 *"รายวิชานี้ช่วยเปิดมุมมองใหม่เกี่ยวกับการพัฒนาและ deploy ระบบบน cloud โดยเฉพาะการใช้ Docker jenkins ฯ อาจารย์อธิบายได้เข้าใจง่าย และยกตัวอย่างที่ใกล้เคียงกับการใช้งานจริง ทำให้สามารถเชื่อมโยงกับงานในอนาคตได้"*


### 🛠️ Suggestions for Improvement

> 💭 *"ในช่วงเริ่มต้นอาจยังไม่ค่อยเข้าใจเนื้อหาหรือมีพื้นฐานมากนัก จึงอยากขอให้ช่วยอธิบายรายละเอียดเพิ่มเติมเกี่ยวกับ workshop ที่ได้รับมอบหมาย เพื่อให้สามารถดำเนินงานได้อย่างถูกต้องเเละเข้าใจ"*


B6534554 ณิชา นันกระโทก
### ✅ Positive Feedback

> 💬 *"ประทับใจในเนื้อหาการเรียน ได้ความรู้ที่สามารถใช้งานได้จริงด้าน DevOp มีการได้ลองทำตามเนื่อหาที่เรียนจริง ได้ประยุกต์เนื้อหาที่เรียนมาใช้ในการทำโปรเจค เช่น Git Docker Phometheus Jenkins สามารถนำสิ่งที่เรียนไปประยุกต์ใช้ได้จริง"*


### 🛠️ Suggestions for Improvement

> 💭 *"อยากให้ปรับปรุงในการวิธีการสอน เนื้อหาที่เรียนเหมาะสมแล้ว แต่วิธีการสอนยังไม่ลงตัว หากแต่ละสัปดาห์มีการทำตามเนื้อหาที่เรียนในห้อง อยากให้โจทย์และวิธีการทำมีความละเอียดและวัดผลได้จริงมากกว่านี้  อาจะมีเนื้อหาขั้นตอนแลปให้นักศึกษาทำตามได้เลยค่ะ"*

---
🌟 Student Feedback Summary – รายวิชา DevOps / Cloud Deployment
✅ จุดแข็งของรายวิชา
เนื้อหาครอบคลุมและมีประโยชน์
เนื้อหาครอบคลุมและช่วยให้เข้าใจภาพรวมของโครงสร้างระบบได้ดี โดยเฉพาะหัวข้อที่เกี่ยวกับ Docker, Jenkins, Git, Prometheus

มีการเชื่อมโยงกับการใช้งานจริง
ตัวอย่างที่ใช้ในการสอนสามารถเชื่อมโยงกับการทำงานจริงได้ดี ทำให้นักศึกษาสามารถประยุกต์ใช้ความรู้กับโปรเจคจริง

อาจารย์ให้คำแนะนำชัดเจน
ประทับใจที่อาจารย์อธิบายขั้นตอนอย่างละเอียด โดยเฉพาะแบบ step-by-step ซึ่งช่วยให้เข้าใจเนื้อหาได้มากขึ้น

🛠️ ข้อเสนอแนะเพื่อการปรับปรุง
สภาพแวดล้อมการเรียน (เช่น โต๊ะเลคเชอร์)
ช่วงแรกของการเรียนในห้องที่ใช้โต๊ะเลคเชอร์ ทำให้เข้าถึงอาจารย์ยาก และไม่เอื้อต่อการเรียนแบบปฏิบัติ ส่งผลต่อความเข้าใจในช่วงกลางภาค

รายละเอียดของ Workshop และ Lab
นักศึกษาบางคนยังขาดพื้นฐานในช่วงเริ่มต้น และอยากให้มีการอธิบายขั้นตอนการทำ workshop/lab อย่างละเอียดมากขึ้น เพื่อให้นำไปปฏิบัติได้อย่างมั่นใจ

ปรับปรุงรูปแบบการสอน
แนะนำให้มีการฝึกปฏิบัติพร้อมคำชี้แจงชัดเจนในแต่ละสัปดาห์ เช่นมี "ใบงาน/ขั้นตอน" ที่ชัดเจนเพื่อให้นักศึกษาทำตามได้ เหมือนในรายวิชา Network
