# 🧠 DocuMind AI

### AI-Powered PDF Question Answering System

<p align="center">
  <img src="https://img.shields.io/badge/React-19-61DAFB?logo=react&logoColor=black" />
  <img src="https://img.shields.io/badge/TypeScript-Enabled-3178C6?logo=typescript&logoColor=white" />
  <img src="https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/Flask-Backend-000000?logo=flask" />
  <img src="https://img.shields.io/badge/Deployment-Vercel-black?logo=vercel" />
  <img src="https://img.shields.io/badge/Backend-Render-46E3B7?logo=render&logoColor=black" />
</p>

<p align="center">
  An intelligent document assistant that allows users to upload PDF documents and interact with their content using natural language.
</p>

<p align="center">
  <a href="https://documind-ai-fronten.vercel.app/"><strong>🌐 Live Demo</strong></a>
  &nbsp; • &nbsp;
  <a href="https://documind-ai-backend-3b9j.onrender.com"><strong>⚙️ Backend API</strong></a>
  &nbsp; • &nbsp;
  <a href="https://github.com/AshlinMirsha/DocuMind-AI"><strong>💻 GitHub Repository</strong></a>
</p>

---

## 🚀 Overview

DocuMind AI is an AI-powered PDF question-answering application designed to simplify document understanding and information retrieval.

Instead of manually searching through lengthy documents, users can upload PDF files and ask questions about their content using natural language.

The application uses Python, Flask, PyMuPDF and Large Language Models through Ollama to process documents and generate answers.

The project is designed around the concept of **Retrieval-Augmented Generation (RAG)**, with semantic retrieval and vector-based document search planned as further development.

---

## 🌐 Live Deployment

| Component | Platform | Deployment |
|---|---|---|
| Frontend | Vercel | [Live Website](https://documind-ai-fronten.vercel.app/) |
| Backend | Render | [Backend Service](https://documind-ai-backend-3b9j.onrender.com) |
| Source Code | GitHub | [Repository](https://github.com/AshlinMirsha/DocuMind-AI) |

**Deployment Architecture:**

- Frontend: React + TypeScript + Vite.
- Backend: Python + Flask.
- Backend hosting: Render.
- Frontend hosting: Vercel.

Note: Render's free-tier instances may sleep after inactivity, causing the first request to take longer.

---

## ✨ Features

### 📄 PDF Processing
- Upload PDF documents.
- Validate uploaded file extensions.
- Extract document text using PyMuPDF.
- Retrieve document page counts.
- Generate unique document identifiers.

### 🤖 AI Integration
- Ollama API integration.
- Llama 3.1 answer generation.
- nomic-embed-text embedding API integration.
- Natural-language question answering.
- Context-based answer generation.

### 🔐 Authentication
- User registration endpoint.
- User login endpoint.
- Supabase integration.

### 🌐 Deployment
- React frontend hosted on Vercel.
- Flask backend hosted on Render.
- Environment-based configuration.
- REST API communication.

---

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| React | Frontend development |
| TypeScript | Type-safe frontend development |
| Vite | Frontend build tool |
| Python | Backend programming |
| Flask | REST API development |
| Flask-CORS | Cross-origin communication |
| PyMuPDF | PDF text extraction |
| Ollama | AI model execution |
| Llama 3.1 | Answer generation |
| nomic-embed-text | Text embedding generation |
| ChromaDB | Planned vector database integration |
| Supabase | Authentication |
| Requests | HTTP communication |
| Gunicorn | Production WSGI server |
| Vercel | Frontend hosting |
| Render | Backend hosting |
| Git & GitHub | Version control |

---

## 🏗️ System Architecture

```text
                    USER
                      |
                      v
              REACT FRONTEND
                (TypeScript)
                      |
                      |
                HTTP Requests
                      |
                      v
               VERCEL HOSTING
                      |
                      |
                      v
                FLASK BACKEND
                 (Render)
                      |
          +-----------+-----------+
          |                       |
          v                       v
      PDF UPLOAD              USER QUESTION
          |                       |
          v                       v
       PyMuPDF                Ollama API
          |                       |
          v                       v
    TEXT EXTRACTION         AI PROCESSING
          |                       |
          v                       |
     DOCUMENT MEMORY             |
          |                       |
          +-----------+-----------+
                      |
                      v
                CONTEXT CREATION
                      |
                      v
                 LLAMA 3.1
                      |
                      v
                GENERATED ANSWER
                      |
                      v
               FLASK REST API
                      |
                      v
               REACT FRONTEND
                      |
                      v
                USER RESPONSE
```

**Planned RAG architecture:**

```text
PDF DOCUMENT
     |
     v
PyMuPDF Extraction
     |
     v
Text Chunking
     |
     v
nomic-embed-text
     |
     v
ChromaDB Vector Storage
     |
     v
User Question
     |
     v
Question Embedding
     |
     v
Semantic Similarity Search
     |
     v
Relevant Document Chunks
     |
     v
Llama 3.1
     |
     v
Context-Aware Answer
     |
     v
Source Page References
```

---

## 🔄 How It Works

### 1. PDF Upload
Users upload PDF documents through the React frontend.

### 2. Text Extraction
The Flask backend receives the PDF and uses PyMuPDF to extract its text.

### 3. Document Processing
The backend stores the extracted document text temporarily and generates a unique document ID.

### 4. Question Processing
Users submit natural-language questions about the uploaded document.

### 5. Context Preparation
The current implementation uses a limited portion of the extracted document text as context.

### 6. AI Answer Generation
The backend sends the prepared context and question to Llama 3.1 through the Ollama API.

### 7. Response Delivery
The generated answer is returned to the frontend through the Flask REST API.

---

## 📂 Project Structure

```text
DocuMind_AI/
│
├── backend/
│   ├── app.py
│   ├── embeddings.py
│   ├── ollama_service.py
│   ├── pdf_processor.py
│   ├── text_chunker.py
│   ├── vector_store.py
│   └── requirements.txt
│
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   │   ├── fileupload.tsx
│   │   │   └── chatwindow.tsx
│   │   │
│   │   ├── services/
│   │   │   ├── api.ts
│   │   │   └── auth.ts
│   │   │
│   │   ├── App.tsx
│   │   ├── main.tsx
│   │   └── style.css
│   │
│   ├── package.json
│   └── index.html
│
├── tests/
│
├── chrome_db/
│
├── requirements.txt
├── .gitignore
├── README.md
└── .env (local only)
```

---

## ⚙️ Installation and Setup

### Prerequisites

Install:

- Python 3.10+
- Node.js and npm
- Git
- Ollama

### 1. Clone the Repository

```bash
git clone https://github.com/AshlinMirsha/DocuMind-AI.git

cd DocuMind-AI
```

### 2. Backend Setup

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Linux:

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

### 3. Configure Environment Variables

Create a local `.env` file.

```env
OLLAMA_URL=http://localhost:11434
OLLAMA_CHAT_MODEL=llama3.1
OLLAMA_EMBED_MODEL=nomic-embed-text

SUPABASE_URL=your_supabase_url
SUPABASE_KEY=your_supabase_key
```

Use the exact variable names expected by your backend code.

Never commit `.env` or publish private credentials.

### 4. Install Ollama Models

Install Ollama from:

https://ollama.com/

Download the models:

```bash
ollama pull llama3.1

ollama pull nomic-embed-text
```

Start Ollama:

```bash
ollama serve
```

Ensure Ollama is accessible at:

```text
http://localhost:11434
```

### 5. Start the Backend

From the project root:

```bash
python backend/app.py
```

The backend runs locally at:

```text
http://localhost:5000
```

### 6. Frontend Setup

Open another terminal:

```bash
cd frontend
```

Install dependencies:

```bash
npm install
```

Create `frontend/.env.local`:

```env
VITE_API_URL=http://localhost:5000
```

Start the frontend:

```bash
npm run dev
```

Frontend runs at:

```text
http://localhost:5173
```

---

## 🔗 API Documentation

The Flask backend exposes the following endpoints:

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Backend service information |
| GET | `/api/health` | Health check |
| POST | `/api/register` | User registration |
| POST | `/api/login` | User authentication |
| POST | `/api/upload` | Upload and extract PDF |
| POST | `/api/chat` | Ask questions about an uploaded PDF |
| POST | `/api/embed-test` | Test embedding generation |
| POST | `/api/chat-test` | Test chat generation |

### Example: PDF Upload

```bash
curl -X POST \
  https://documind-ai-backend-3b9j.onrender.com/api/upload \
  -F "file=@document.pdf"
```

### Example: Chat Request

```bash
curl -X POST \
  https://documind-ai-backend-3b9j.onrender.com/api/chat \
  -H "Content-Type: application/json" \
  -d '{
    "documentId": "YOUR_DOCUMENT_ID",
    "question": "Summarize this document"
  }'
```

### Example: Health Check

```bash
curl https://documind-ai-backend-3b9j.onrender.com/api/health
```

Expected response:

```json
{
  "service": "DocuMind AI Backend",
  "status": "healthy"
}
```

---

## ☁️ Deployment Architecture

### Frontend — Vercel

The React frontend is deployed through Vercel.

Live URL:

https://documind-ai-fronten.vercel.app/

Environment variable:

```env
VITE_API_URL=https://documind-ai-backend-3b9j.onrender.com
```

### Backend — Render

The Python Flask backend is deployed through Render.

Live URL:

https://documind-ai-backend-3b9j.onrender.com

Production start command:

```bash
gunicorn backend.app:app --bind 0.0.0.0:$PORT
```

Build command:

```bash
pip install -r requirements.txt
```

Configure production environment variables in the Render dashboard.

**Production considerations:**

- Ollama must be accessible through a remotely hosted inference service.
- Localhost URLs cannot be used for production AI connectivity.
- In-memory document storage is temporary and is not suitable for persistent production workloads.
- ChromaDB requires persistent storage or a separately hosted vector database.
- Configure CORS to allow the deployed frontend domain.

---

## 🔮 Future Enhancements

- [ ] Complete Retrieval-Augmented Generation pipeline.
- [ ] Text chunking with configurable overlap.
- [ ] ChromaDB vector storage integration.
- [ ] Semantic similarity search.
- [ ] PDF page-level source references.
- [ ] Persistent document storage.
- [ ] Conversation history.
- [ ] Multiple PDF document comparison.
- [ ] Streaming AI responses.
- [ ] Improved authentication and authorization.
- [ ] Document management dashboard.
- [ ] Support for additional document formats.
- [ ] Improved AI response accuracy.

---

## 🎯 Project Objective

The primary objective of DocuMind AI is to make document understanding faster, easier and more interactive.

By combining PDF processing, natural-language interaction and Large Language Models, the project aims to reduce manual document searching and improve information accessibility.

The long-term goal is to develop a complete RAG-based document intelligence platform with semantic retrieval and reliable source references.

---

## 👩‍💻 Author

**Ashlin Mirsha R K**

B.Tech – Computer Science and Engineering

Karunya Institute of Technology and Sciences

GitHub: [@AshlinMirsha](https://github.com/AshlinMirsha)

---

## ⭐ Support

If you find DocuMind AI interesting, consider giving the repository a star!

Your support and feedback are appreciated.

<p align="center">
  <strong>Built with ❤️ by Ashlin Mirsha</strong>
</p>