
# Docker-Based RAG Application

## Project Overview

A containerized Retrieval-Augmented Generation (RAG) application that allows users to ask questions about a Spotify-like web application architecture PDF and receive context-based answers using LangChain and OpenAI.

The frontend and backend run as independent Docker containers managed using Docker Compose.

## Features

- PDF document loading and text extraction
- Text splitting and chunking
- Local Hugging Face embeddings
- FAISS-based semantic search
- Context-based answer generation using OpenAI
- FastAPI REST API
- Interactive Streamlit user interface
- Independent frontend and backend Docker containers
- Secure runtime API key configuration

## Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python 3.12 |
| Frontend | Streamlit |
| Backend | FastAPI |
| API Communication | Requests |
| RAG Framework | LangChain |
| Document Loader | PyPDFLoader |
| Text Splitter | RecursiveCharacterTextSplitter |
| Embedding Model | all-MiniLM-L6-v2 |
| Vector Store | FAISS |
| LLM | OpenAI GPT-4o-mini |
| Containerization | Docker |
| Container Orchestration | Docker Compose |

## Application Architecture

```mermaid
flowchart TD
    A[User] --> B[Streamlit Frontend - Port 8501]
    B -->|REST API| C[FastAPI Backend - Port 8000]
    C --> D[LangChain RAG Pipeline]
    E[PDF Document] --> F[Text Splitting]
    F --> G[Hugging Face Embeddings]
    G --> H[FAISS Vector Store]
    D --> I[Retriever]
    H --> I
    I --> J[Prompt Template]
    J --> K[OpenAI LLM]
    K --> C
    C --> B
```

## Project Structure

```text
docker_rag_app/
├── backend/
│   ├── Dockerfile
│   ├── .dockerignore
│   ├── main.py
│   ├── rag_app.py
│   ├── requirements.txt
│   └── spotify_web_app_architecture.pdf
├── frontend/
│   ├── Dockerfile
│   ├── .dockerignore
│   ├── app.py
│   └── requirements.txt
├── .gitignore
├── docker-compose.yml
└── README.md
```

## Prerequisites

- Docker Desktop
- Docker Compose
- OpenAI API key
- Internet connection for initial dependency and embedding model downloads

## Environment Configuration

Create a `.env` file in the main project directory.

```env
OPENAI_API_KEY=your_openai_api_key
```

Never commit the actual `.env` file or API key to GitHub.

## Build and Run

Start Docker Desktop and execute:

```bash
docker compose up --build
```

Alternatively, build the images individually:

```bash
docker compose build frontend
docker compose build backend
docker compose up
```

## Access the Application

| Service | URL |
|---|---|
| Streamlit Frontend | http://localhost:8501 |
| FastAPI Backend | http://localhost:8000 |
| Swagger API Documentation | http://localhost:8000/docs |

## Example Questions

- What is the frontend technology stack?
- Explain the web application architecture.
- Provide the data storage layout.
- What is the role of Redis?
- How does the backend API work?

## Useful Docker Commands

```bash
# Check running containers
docker compose ps

# View backend logs
docker compose logs backend

# Start containers in the background
docker compose up -d

# Stop containers
docker compose stop

# Stop and remove containers
docker compose down
```

## Implementation Results

- PDF pages processed: 6
- Text chunks generated: 27
- Chunk size: 500 characters
- Chunk overlap: 50 characters
- Retrieved chunks: Top 3
- Docker containers: 2
- Successful API response: HTTP 200 OK

## Security

- API keys are managed using environment variables.
- Sensitive files are excluded using `.gitignore`.
- Unnecessary build files are excluded using `.dockerignore`.
- The OpenAI API key is passed only to the backend container at runtime.
- The frontend does not receive the OpenAI API key.

## Key Learnings

- Implementing an end-to-end LangChain RAG pipeline
- Developing independent frontend and backend services
- REST API integration
- Building and managing Docker containers
- Docker Compose networking
- Understanding Docker layer caching
- Troubleshooting dependency and application errors
- Managing API credentials across containers

## Current Limitations

- Supports a single PDF document.
- The FAISS vector store is stored in memory and rebuilt at backend startup.
- Answer generation requires a valid OpenAI API key and internet access.

## Future Enhancements

- Multi-PDF support
- Source citations and page references
- Persistent vector storage
- Conversation history
- Docker Secrets for improved credential management

## Author

Kosalaraman K

Developed as part of my hands-on GenAI Architect learning journey at Social Eagle.AI.

This is an educational project using a sample Spotify-like application architecture document and is not affiliated with Spotify.
