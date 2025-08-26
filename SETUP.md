# Quick Setup Guide

## Prerequisites
- Docker and Docker Compose installed
- Ollama installed and running locally

## Step 1: Install and Start Ollama
```bash
# Install Ollama (if not already installed)
curl -fsSL https://ollama.ai/install.sh | sh

# Start Ollama service
ollama serve

# Pull a model (in a new terminal)
ollama pull llama2
```

## Step 2: Create Environment File
Create a `.env` file in the project root with:
```bash
# Django Settings
SECRET_KEY=your-secret-key-here-change-in-production
DEBUG=True

# Database Settings
DB_NAME=quiz_db
DB_USER=quiz_user
DB_PASSWORD=quiz_password
DB_HOST=db
DB_PORT=5432

# Ollama Configuration
OLLAMA_BASE_URL=http://host.docker.internal:11434
OLLAMA_MODEL=llama2
```

## Step 3: Run the Application
```bash
docker-compose up --build
```

## Step 4: Access the Application
Open your browser and go to: http://localhost:8000

## How to Use
1. Enter any topic (e.g., "Python Programming", "World History")
2. Click "Generate Quiz" - Ollama Local AI will create 5 questions
3. Answer all questions and submit
4. View your results and learn from feedback

## Available Models
You can use any Ollama model. Popular options:
- `llama2` - General purpose
- `mistral` - Fast and efficient
- `codellama` - Good for programming
- `llama2:13b` - Larger, more capable

Change the model by updating `OLLAMA_MODEL` in your `.env` file.

## Troubleshooting
- If you get Ollama connection errors, ensure Ollama is running: `ollama serve`
- If you get database connection errors, wait a few seconds for PostgreSQL to start
- Check Ollama status: `curl http://localhost:11434/api/tags`
- View logs: `docker-compose logs web`

## Stop the Application
```bash
docker-compose down
```

## Development Mode
To run without Docker:
```bash
pip install -r requirements.txt
export OLLAMA_BASE_URL=http://localhost:11434
export OLLAMA_MODEL=llama2
python manage.py migrate
python manage.py runserver
```
