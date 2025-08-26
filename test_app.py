#!/usr/bin/env python3
"""
Simple test script to verify the Django application can start without errors.
"""

import os
import sys
import django
from django.conf import settings

def test_django_setup():
    """Test if Django can be configured and started."""
    try:
        # Add the project directory to Python path
        project_dir = os.path.dirname(os.path.abspath(__file__))
        sys.path.insert(0, project_dir)
        
        # Set Django settings
        os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'quiz_project.settings')
        
        # Configure Django
        django.setup()
        
        # Test imports
        from quiz.models import Quiz, Question, QuizAttempt
        from quiz.views import home, create_quiz, take_quiz, quiz_result
        
        print("✅ Django setup successful!")
        print("✅ All models imported successfully!")
        print("✅ All views imported successfully!")
        
        # Test requests library import
        try:
            import requests
            print("✅ Requests library imported successfully!")
        except ImportError as e:
            print(f"❌ Requests import failed: {e}")
            return False
        
        # Test model creation (without saving to database)
        quiz = Quiz(topic="Test Quiz")
        question = Question(
            quiz=quiz,
            question_text="Test question?",
            options=["A", "B", "C", "D"],
            correct_answer=0
        )
        attempt = QuizAttempt(
            quiz=quiz,
            user_answers={},
            score=3,
            total_questions=5
        )
        
        print("✅ Model instances created successfully!")
        print("✅ Application is ready to run with Ollama Local AI!")
        
        return True
        
    except Exception as e:
        print(f"❌ Error during Django setup: {e}")
        return False

if __name__ == "__main__":
    success = test_django_setup()
    sys.exit(0 if success else 1)
