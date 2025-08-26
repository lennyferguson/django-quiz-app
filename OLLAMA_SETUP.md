# Ollama Local AI Setup Guide

This guide will help you set up Ollama Local AI to work with the Django Quiz Generator application.

## What is Ollama?

Ollama is a local AI platform that allows you to run large language models (LLMs) on your own machine. This means:
- No external API costs
- No internet dependency for AI features
- Complete privacy and data control
- Fast response times

## Installation

### Step 1: Install Ollama

**macOS:**
```bash
curl -fsSL https://ollama.ai/install.sh | sh
```

**Linux:**
```bash
curl -fsSL https://ollama.ai/install.sh | sh
```

**Windows:**
Download from [https://ollama.ai/download](https://ollama.ai/download)

### Step 2: Start Ollama Service

```bash
ollama serve
```

This will start the Ollama service on port 11434. Keep this terminal window open.

### Step 3: Pull a Model

In a new terminal window, pull a model:

```bash
# Pull the default llama2 model (recommended for beginners)
ollama pull llama2

# Or try other models:
ollama pull mistral      # Fast and efficient
ollama pull codellama    # Good for programming topics
ollama pull llama2:13b   # Larger, more capable model
ollama pull gemma3:1b    # This produces the fastest results for this quiz, even though factual accuracy is not the best.
```

## Testing Ollama

### Test 1: Basic Connectivity

```bash
# Check if Ollama is running
curl http://localhost:11434/api/tags
```

You should see a JSON response with available models.

### Test 2: Run the Test Script

```bash
python3 test_ollama.py
```

This will test both connectivity and content generation.

### Test 3: Manual Test

```bash
# Test a simple prompt
curl -X POST http://localhost:11434/api/generate \
  -H "Content-Type: application/json" \
  -d '{
    "model": "llama2",
    "prompt": "What is 2+2?",
    "stream": false
  }'
```

## Available Models

### Popular Models for Quiz Generation

1. **llama2** (Recommended)
   - Good general knowledge
   - Balanced performance
   - ~4GB download
   ```bash
   ollama pull llama2
   ```

2. **mistral**
   - Fast and efficient
   - Good for quick responses
   - ~4GB download
   ```bash
   ollama pull mistral
   ```

3. **codellama**
   - Excellent for programming topics
   - Good for technical quizzes
   - ~4GB download
   ```bash
   ollama pull codellama
   ```

4. **llama2:13b**
   - More capable than standard llama2
   - Better reasoning abilities
   - ~7GB download
   ```bash
   ollama pull llama2:13b
   ```
   
   **gemma3:1b**
   - Gemma is a lightweight, family of models from Google built on Gemini technology
   - The Gemma 3 models are multimodal—processing text and images—and feature a 128K context window with support for over 140 languages.
   - ~800MB download
   ```bash
   ollama pull gemma3:1b
   ```

### Model Management

```bash
# List installed models
ollama list

# Remove a model
ollama rm llama2

# Get model info
ollama show llama2
```

## Configuration

### Environment Variables

The application uses these environment variables:

```bash
# Ollama API endpoint (default: http://host.docker.internal:11434)
OLLAMA_BASE_URL=http://host.docker.internal:11434

# Model to use (default: llama2)
OLLAMA_MODEL=llama2
```

### Docker Configuration

The Docker setup includes:
- `extra_hosts` configuration to access host machine
- Port forwarding to reach Ollama on localhost:11434
- Environment variables for Ollama configuration

## Troubleshooting

### Common Issues

1. **"Cannot connect to Ollama API"**
   ```bash
   # Check if Ollama is running
   ps aux | grep ollama
   
   # Start Ollama if not running
   ollama serve
   ```

2. **"Model not found"**
   ```bash
   # List available models
   ollama list
   
   # Pull the required model
   ollama pull llama2
   ```

3. **Docker can't reach Ollama**
   ```bash
   # Test from host
   curl http://localhost:11434/api/tags
   
   # Test from Docker container
   docker run --rm curlimages/curl curl http://host.docker.internal:11434/api/tags
   ```

4. **Slow response times**
   - Use a smaller model (mistral instead of llama2:13b)
   - Ensure adequate RAM (8GB+ recommended)
   - Close other resource-intensive applications

### Performance Tips

1. **Hardware Requirements:**
   - RAM: 8GB minimum, 16GB recommended
   - Storage: 10GB free space for models
   - CPU: Modern multi-core processor

2. **Model Selection:**
   - Start with `llama2` for general use
   - Use `mistral` for faster responses
   - Use `codellama` for programming topics

3. **Optimization:**
   - Keep only necessary models installed
   - Restart Ollama service periodically
   - Monitor system resources

## Integration with Django App

### How It Works

1. User enters a quiz topic
2. Django app sends prompt to Ollama API
3. Ollama generates quiz questions locally
4. Django app parses response and creates quiz
5. User takes the quiz and sees results

### API Endpoints Used

- `GET /api/tags` - List available models
- `POST /api/generate` - Generate content

### Example API Call

```python
import requests

payload = {
    "model": "llama2",
    "prompt": "Create a quiz about Python programming...",
    "stream": False,
    "options": {
        "temperature": 0.7,
        "top_p": 0.9
    }
}

response = requests.post(
    "http://localhost:11434/api/generate",
    json=payload
)
```

## Security Considerations

- Ollama runs locally on your machine
- No data is sent to external servers
- API is accessible only on localhost by default
- Consider firewall rules for production deployments

## Next Steps

1. Install Ollama: `curl -fsSL https://ollama.ai/install.sh | sh`
2. Start service: `ollama serve`
3. Pull model: `ollama pull llama2`
4. Test setup: `python3 test_ollama.py`
5. Run Django app: `docker-compose up --build`

For more information, visit [https://ollama.ai](https://ollama.ai)
