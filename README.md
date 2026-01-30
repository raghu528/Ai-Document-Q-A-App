# AI-Powered Document & Multimedia Q&A Web App

## Overview
This is a full-stack AI-powered web application that allows users to upload PDF, audio, and video files and interact with an AI chatbot to ask questions, summarize content, and jump to relevant timestamps in multimedia files.

## Features
- Upload PDFs, Audio, and Video
- AI-powered Q&A chatbot
- Document summarization
- Timestamp-based media playback
- Full Docker support
- CI pipeline using GitHub Actions

## Tech Stack
- Backend: FastAPI (Python)
- Frontend: React (Vite)
- AI: OpenAI (LLM + Whisper-ready)
- Containerization: Docker, Docker Compose
- CI/CD: GitHub Actions

## Walkthrough Video
https://drive.google.com/file/d/1hY1m0NN-sy1eRjNcDavV_3vIp5zMQgkp/view?usp=sharing

## Setup (Local)

### Without Docker
```bash
cd backend
venv\Scripts\activate
python -m uvicorn main:app --reload

cd frontend
npm run dev
