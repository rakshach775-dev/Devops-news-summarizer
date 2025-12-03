# DevOpsified News Summarization Web App

A FastAPI-based web application that scrapes online news articles and summarizes them using Transformer models.

## Tech Stack

- Python, FastAPI
- Huggingface Transformers
- Newspaper3k
- Docker
- GitHub Actions (CI/CD)

## How to Run Locally

```bash
git clone https://github.com/sathvikmr09/devops-news-summarizer.git
cd devops-news-summarizer
python -m venv venv
source venv/bin/activate  # On Windows: .\venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
