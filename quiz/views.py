from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.contrib import messages
from .models import Quiz, Question, QuizAttempt
import requests
import json
from django.conf import settings
import os


def home(request):
    """Home page with quiz topic input"""
    return render(request, 'quiz/home.html')

@csrf_exempt
def create_quiz(request):
    """Create a new quiz using Ollama Local API"""

    if request.method == 'POST':
        topic = request.POST.get('topic')
        if not topic:
            return JsonResponse({'error': 'Topic is required'}, status=400)
        
        try:
            # Create quiz
            quiz = Quiz.objects.create(topic=topic)
            
            # Prepare Ollama API request
            ollama_url = f"{settings.OLLAMA_BASE_URL}/api/generate"
            model = settings.OLLAMA_MODEL
            prompt = f"""
            Create a quiz with 5 multiple choice questions about {topic}. 
            Each question will have an array of 4 options (A, B, C, D), where each option is a plausible answer to the question, but only one of the options is correct.
            
            Format the response as JSON:
            {{
                "questions": [
                    {{
                        "question": "Question text here?",
                        "options": ["Option A", "Option B", "Option C", "Option D"],
                        "correct_answer": 0
                    }}
                ]
            }}
            
            Make sure the questions are educational and the correct_answer is the index (0-3) of the correct option.
            Make sure that the options aren't literally ["Option A", "Option B", "Option C", "Option D"] but instead are the plausible answers to the question.
            """
            
            payload = {
                "model": model,
                "prompt": prompt,
                "stream": False,
                "options": {
                    "temperature": 0.7,
                    "top_p": 0.9
                }
            }
            
            # Make request to Ollama API
            response = requests.post(ollama_url, json=payload, timeout=3600)
            response.raise_for_status()
            
            # Parse the response
            response_data = response.json()
            content = response_data.get('response', '')
            
            try:
                # Extract JSON from the response
                start = content.find('{')
                end = content.rfind('}') + 1
                if start != -1 and end != 0:
                    json_str = content[start:end]
                    quiz_data = json.loads(json_str)
                    
                    # Create questions
                    for q_data in quiz_data['questions']:
                        Question.objects.create(
                            quiz=quiz,
                            question_text=q_data['question'],
                            options=q_data['options'],
                            correct_answer=q_data['correct_answer']
                        )
                    
                    return JsonResponse({
                        'success': True,
                        'quiz_id': quiz.id,
                        'message': f'Quiz created successfully with {len(quiz_data["questions"])} questions using Ollama!'
                    })
                else:
                    raise ValueError("No JSON found in response")
                    
            except (json.JSONDecodeError, KeyError, ValueError) as e:
                # If JSON parsing fails, create a simple fallback quiz
                fallback_questions = [
                    {
                        'question': f'What is the main topic of {topic}?',
                        'options': ['Option A', 'Option B', 'Option C', 'Option D'],
                        'correct_answer': 0
                    }
                ] * 5
                
                for q_data in fallback_questions:
                    Question.objects.create(
                        quiz=quiz,
                        question_text=q_data['question'],
                        options=q_data['options'],
                        correct_answer=q_data['correct_answer']
                    )
                
                return JsonResponse({
                    'success': True,
                    'quiz_id': quiz.id,
                    'message': 'Quiz created with fallback questions due to API response format issue.'
                })
                
        except requests.exceptions.RequestException as e:
            return JsonResponse({'error': f'Ollama API connection error: {str(e)}'}, status=500)
        except Exception as e:
            return JsonResponse({'error': f'Error creating quiz: {str(e)}'}, status=500)
    
    return JsonResponse({'error': 'Invalid request method'}, status=405)

def take_quiz(request, quiz_id):
    """Display quiz questions for user to answer"""
    quiz = get_object_or_404(Quiz, id=quiz_id)
    questions = quiz.get_questions()
    
    if request.method == 'POST':
        # Process quiz submission
        user_answers = {}
        score = 0
        
        for question in questions:
            answer_key = f'question_{question.id}'
            user_answer = request.POST.get(answer_key)
            
            if user_answer is not None:
                user_answer = int(user_answer)
                user_answers[question.id] = user_answer
                
                if user_answer == question.correct_answer:
                    score += 1
        
        # Save quiz attempt
        attempt = QuizAttempt.objects.create(
            quiz=quiz,
            user_answers=user_answers,
            score=score,
            total_questions=questions.count()
        )
        
        return redirect('quiz_result', attempt_id=attempt.id)
    
    context = {
        'quiz': quiz,
        'questions': questions,
    }
    return render(request, 'quiz/take_quiz.html', context)

def quiz_result(request, attempt_id):
    """Display quiz results"""
    attempt = get_object_or_404(QuizAttempt, id=attempt_id)
    questions = attempt.quiz.get_questions()
    
    # Prepare question results for display
    question_results = []
    for question in questions:
        user_answer = attempt.user_answers.get(str(question.id))
        is_correct = user_answer == question.correct_answer if user_answer is not None else False
        
        question_results.append({
            'question': question,
            'user_answer': user_answer,
            'correct_answer': question.correct_answer,
            'is_correct': is_correct,
            'user_answer_text': question.options[user_answer] if user_answer is not None else 'Not answered',
            'correct_answer_text': question.get_correct_option(),
        })
    
    context = {
        'attempt': attempt,
        'question_results': question_results,
    }
    return render(request, 'quiz/quiz_result.html', context)
