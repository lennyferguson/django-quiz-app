# Django Quiz Generator

A modern web application that uses Django, PostgreSQL, and Ollama Local AI to generate and administer quizzes on any topic.

## Features

- 🤖 **Local AI-Powered Quiz Generation**: Uses Ollama Local AI to create quizzes on any topic
- 🎯 **Multiple Choice Questions**: Each quiz contains 5 questions with 4 options each
- 📊 **Score Tracking**: View your results with detailed feedback
- 🎨 **Modern UI**: Beautiful, responsive design with Bootstrap 5
- 🐳 **Docker Ready**: Complete containerization with Docker and Docker Compose
- 🗄️ **PostgreSQL Database**: Robust data storage with PostgreSQL
- 🏠 **Local AI**: No external API costs - runs completely locally

## Prerequisites

- Docker and Docker Compose
- Ollama installed and running locally
- A local LLM model (e.g., llama2, mistral, codellama)

## Quick Start

1. **Install and start Ollama**
   ```bash
   # Install Ollama (if not already installed)
   curl -fsSL https://ollama.ai/install.sh | sh
   
   # Start Ollama service
   ollama serve
   
   # Pull a model (in a new terminal)
   ollama pull llama2
   ```

2. **Clone or download this project**

3. **Set up environment variables**
   
   Create a `.env` file in the project root with the following content:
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
   OLLAMA_MODEL=gemma3:1b
   ```

4. **Run the application**
   ```bash
   docker-compose up --build
   ```

5. **Access the application**
   
   Open your browser and go to: http://localhost:8000

## How to Use

1. **Create a Quiz**
   - Enter any topic you're interested in (e.g., "Python Programming", "World History", "Space Science")
   - Click "Generate Quiz"
   - Wait for Ollama to create 5 questions

2. **Take the Quiz**
   - Read each question carefully
   - Select one answer from the 4 options provided
   - Submit your answers

3. **View Results**
   - See your score and percentage
   - Review correct and incorrect answers
   - Learn from the feedback

## Project Structure

```
django-quiz-app/
├── quiz/                          # Main Django app
│   ├── models.py                  # Database models
│   ├── views.py                   # View logic
│   ├── urls.py                    # URL routing
│   ├── templates/quiz/            # HTML templates
│   └── management/commands/       # Custom management commands
├── quiz_project/                  # Django project settings
├── requirements.txt               # Python dependencies
├── Dockerfile                     # Docker configuration
├── docker-compose.yml            # Docker Compose setup
└── README.md                     # This file
```

## Database Models

- **Quiz**: Stores quiz metadata (topic, creation date)
- **Question**: Stores individual questions with options and correct answers
- **QuizAttempt**: Stores user quiz attempts and scores

## API Integration

The application integrates with Ollama Local API to generate quiz questions. The AI creates:
- 5 multiple choice questions
- 4 options per question
- 1 correct answer per question
- Educational content based on the provided topic

## Available Models

You can use any model available in Ollama. Some popular options:
- `llama2` - General purpose model
- `mistral` - Fast and efficient
- `codellama` - Good for programming topics
- `llama2:13b` - Larger, more capable model
- `gemma3:1b` - Gemma is a lightweight, family of models from Google built on Gemini technology

To change the model, update the `OLLAMA_MODEL` environment variable in your `.env` file.

## Development

To run the application in development mode:

```bash
# Install dependencies
pip install -r requirements.txt

# Set up environment variables
export OLLAMA_BASE_URL=http://localhost:11434
export OLLAMA_MODEL=llama2

# Run migrations
python manage.py migrate

# Start development server
python manage.py runserver
```

## Production Deployment

For production deployment:

1. Change `DEBUG=False` in settings
2. Use a strong `SECRET_KEY`
3. Configure proper database credentials
4. Set up static file serving
5. Use HTTPS
6. Configure proper logging
7. Ensure Ollama is running on the host machine

## Troubleshooting

### Common Issues

1. **Ollama Connection Error**
   - Ensure Ollama is running: `ollama serve`
   - Check if the model is downloaded: `ollama list`
   - Verify the API endpoint: `curl http://localhost:11434/api/tags`

2. **Database Connection Error**
   - Make sure PostgreSQL container is running
   - Check database credentials in `.env` file

3. **Docker Issues**
   - Ensure Docker and Docker Compose are installed
   - Try rebuilding containers: `docker-compose up --build`
   - Check if `host.docker.internal` is accessible

### Logs

View application logs:
```bash
docker-compose logs web
```

View database logs:
```bash
docker-compose logs db
```

Check Ollama status:
```bash
curl http://localhost:11434/api/tags
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

This project is open source and available under the MIT License.

## Support

If you encounter any issues or have questions, please open an issue on the project repository.
