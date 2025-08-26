from django.db import models
import json

class Quiz(models.Model):
    topic = models.CharField(max_length=200)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"Quiz on {self.topic}"
    
    def get_questions(self):
        return self.question_set.all().order_by('id')

class Question(models.Model):
    quiz = models.ForeignKey(Quiz, on_delete=models.CASCADE)
    question_text = models.TextField()
    options = models.JSONField()  # Store as JSON: ["option1", "option2", "option3", "option4"]
    correct_answer = models.IntegerField()  # Index of correct option (0-3)
    
    def __str__(self):
        return f"{self.quiz.topic} - {self.question_text[:50]}..."
    
    def get_correct_option(self):
        return self.options[self.correct_answer]

class QuizAttempt(models.Model):
    quiz = models.ForeignKey(Quiz, on_delete=models.CASCADE)
    user_answers = models.JSONField()  # Store as JSON: {"question_id": selected_option_index}
    score = models.IntegerField()
    total_questions = models.IntegerField()
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"Attempt on {self.quiz.topic} - Score: {self.score}/{self.total_questions}"
    
    def get_percentage(self):
        return (self.score / self.total_questions) * 100
