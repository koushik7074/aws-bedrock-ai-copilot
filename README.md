# 🚀 AWS Bedrock AI Copilot (Nova Lite)

A cloud-native AI Copilot built on **AWS Bedrock (Amazon Nova Lite)** that supports:

* 💬 General AI Chat (Q&A)
* 📄 Document Summarization
* 📚 Ask Questions About Uploaded Documents

Built using a modern **FastAPI + Streamlit + Docker** stack and deployed on **AWS EC2 with IAM role-based authentication**.

---

## 🌐 Live Architecture

```
User (Browser)
      │
      ▼
Streamlit UI  ←→  FastAPI Backend  ←→  AWS Bedrock (Nova Lite)
                       │
                       ▼
                    S3 (documents)
```

---

## ✨ Features

* Amazon Nova Lite via AWS Bedrock
* FastAPI production backend
* Streamlit interactive UI
* PDF/TXT document processing
* Fully Dockerized
* Cloud deployment on AWS EC2
* Secure IAM role authentication 

---

## 🧠 Tech Stack

| Layer            | Technology                     |
| ---------------- | ------------------------------ |
| LLM              | AWS Bedrock (Amazon Nova Lite) |
| Backend          | FastAPI                        |
| Frontend         | Streamlit                      |
| Cloud            | AWS EC2 + IAM                  |
| Storage          | Amazon S3                      |
| Containerization | Docker + Docker Compose        |
| SDK              | boto3                          |

---

## 🔄 Request Flow

```
User uploads report.pdf
        │
        ▼
FastAPI validates file
        │
        ▼
Text extraction (PyPDF2)
        │
        ▼
Bedrock API call (Nova Lite)
        │
        ▼
JSON response → Streamlit UI
```

---

## 🎨 UI Overview

```
┌─────────────────────────────────────────┐
│         AWS Bedrock AI Copilot          │
├──────────┬──────────────┬───────────────┤
│   Ask    │  Summarize   │ Ask Document  │
│          │              │               │
│ [input]  │ [upload]     │ [upload]      │
│ [button] │ [button]     │ [question]    │
│ [answer] │ [summary]    │ [answer]      │
└──────────┴──────────────┴───────────────┘
```

---

## 📁 Project Structure

```
aws-bedrock-ai-copilot/
│
├── app/
│   ├── __init__.py
│   ├── main.py              # FastAPI app
│   ├── schemas.py           # Pydantic models
│   └── bedrock_client.py    # Bedrock wrapper
│
├── streamlit_app.py         # Frontend
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

---

## 🐳 Docker Architecture

```
Docker Container 1          Docker Container 2
┌─────────────────┐         ┌─────────────────┐
│   FastAPI       │ ←──────→│   Streamlit     │
│   port 8000     │  HTTP   │   port 8501     │
└─────────────────┘         └─────────────────┘
        │
        ▼
   AWS Bedrock
```

---

## ☁️ AWS Deployment (EC2)

### Prerequisites

* EC2 instance (Amazon Linux)
* IAM Role with Bedrock access
* Ports open: 22, 8000, 8501

---

### 1️⃣ SSH into EC2

```bash
ssh -i your-key.pem ec2-user@YOUR_EC2_IP
```

---

### 2️⃣ Install Docker

```bash
sudo yum update -y
sudo yum install docker -y
sudo service docker start
sudo usermod -aG docker ec2-user
newgrp docker
```

---

### 3️⃣ Install Docker Compose

```bash
sudo curl -L https://github.com/docker/compose/releases/latest/download/docker-compose-$(uname -s)-$(uname -m) -o /usr/local/bin/docker-compose
sudo chmod +x /usr/local/bin/docker-compose
```

---

### 4️⃣ Clone Repo

```bash
git clone https://github.com/YOUR_USERNAME/aws-bedrock-ai-copilot.git
cd aws-bedrock-ai-copilot
```

---

### 5️⃣ Create `.env`

```bash
nano .env
```

Paste:

```
REGION=us-east-1
MODEL_ID=amazon.nova-lite-v1:0
```

---

### 6️⃣ Deploy

```bash
docker-compose up -d --build
```

---

## 🌍 Access Live App

```
http://YOUR_EC2_IP:8501      ← Streamlit UI
http://YOUR_EC2_IP:8000/docs ← API Docs
```


---

## 🚀 Future Improvements

* RAG with vector DB (FAISS / OpenSearch)
* Multi-document chat
* Auth + user sessions
* Streaming responses
* Kubernetes deployment


---

## 📜 License

MIT License

---

⭐ If you found this useful, give it a star!
