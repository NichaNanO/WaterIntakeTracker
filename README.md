
# ☁️ Serverless and Cloud Architectures - ASSIGNMENTFINAL

> รายวิชา: **ENG23 3074 - Serverless and Cloud Architectures**  
> ผู้สอน: Dr. Nuntawut Kaoungku
> สมาชิก
1 B6508852 ชัญญาณัฏฐ์ สอดศรี
2 B6511005 เนตรนภา สารวัน
3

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

## 📊 Monitoring (ติดตามและแสดงผล)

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

## ⚓ Docker Swarm (จัดการคลัสเตอร์คอนเทนเนอร์)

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

## 🔁 Jenkins (ระบบ CI/CD)

> วางเนื้อหาเกี่ยวกับ Jenkins pipeline, build automation, integration กับ Git

---

## 🌍 Terraform (Infrastructure as Code)


## 🌟 Student Feedback: 

B6508852 ชัญญาณัฏฐ์ สอดศรี
### ✅ Positive Feedback

> 💬 *"เนื้อหาของรายวิชาครอบคลุมดีมาก หลังจากเรียนจบแล้วสามารถมองเห็น **ภาพรวมของโครงสร้าง** ได้ชัดเจนขึ้น  
จากที่ตอนแรกไม่เข้าใจอะไรเลย ก็เริ่มเข้าใจขึ้นมาก  
อีกหนึ่งสิ่งที่ประทับใจคือ **อาจารย์ให้คำแนะนำอย่างละเอียด** หลาย ๆ ครั้งอาจารย์บอกแบบ step by step เลย"*

---

### 🛠️ Suggestions for Improvement

> 💭 *"ในตอนแรกที่เรียนห้องโต๊ะเลคเชอร์ รู้สึกว่าไม่ได้อะไรเลย  
ด้วยเนื้อหาที่ถ้าไม่ได้ลองทำจะไม่สามารถเข้าใจได้เลย  
พอเป็นโต๊ะแบบนั้นการเข้าถึงอาจารย์ลำบาก เดินยาก คนเต็มบ่อย  
ทำให้ไม่ค่อยเข้าใจเนื้อหาส่วนพาร์ทกลางภาคเท่าไหร่  
พึ่งมาเข้าใจตอนทำ assignment หลัง ๆ"*


B6511005 เนตรนภา สารวัน
### ✅ Positive Feedback

> 💬 *"รายวิชานี้ช่วยเปิดมุมมองใหม่เกี่ยวกับการพัฒนาและ deploy ระบบบน cloud โดยเฉพาะการใช้ Docker jenkins ฯ อาจารย์อธิบายได้เข้าใจง่าย และยกตัวอย่างที่ใกล้เคียงกับการใช้งานจริง ทำให้สามารถเชื่อมโยงกับงานในอนาคตได้"*

---

### 🛠️ Suggestions for Improvement

> 💭 *"ในช่วงเริ่มต้นอาจยังไม่ค่อยเข้าใจเนื้อหาหรือมีพื้นฐานมากนัก จึงอยากขอให้ช่วยอธิบายรายละเอียดเพิ่มเติมเกี่ยวกับ workshop ที่ได้รับมอบหมาย เพื่อให้สามารถดำเนินงานได้อย่างถูกต้องเเละเข้าใจ"*


B6534554 ณิชา นันกระโทก
### ✅ Positive Feedback

> 💬 *"ประทับใจในเนื้อหาการเรียน ได้ความรู้ที่สามารถใช้งานได้จริงด้าน DevOp มีการได้ลองทำตามเนื่อหาที่เรียนจริง ได้ประยุกต์เนื้อหาที่เรียนมาใช้ในการทำโปรเจค เช่น Git Docker Phometheus Jenkins สามารถนำสิ่งที่เรียนไปประยุกต์ใช้ได้จริง"*

---

### 🛠️ Suggestions for Improvement

> 💭 *"อยากให้ปรับปรุงในการวิธีการสอน เนื้อหาที่เรียนเหมาะสมแล้ว แต่วิธีการสอนยังไม่ลงตัว หากแต่ละสัปดาห์มีการทำตามเนื้อหาที่เรียนในห้อง อยากให้โจทย์และวิธีการทำมีความละเอียดและวัดผลได้จริงมากกว่านี้ เช่น วิชา Network อาจะมีเนื้อหาขั้นตอนแลปให้นักศึกษาทำตามได้เลยค่ะ"*
