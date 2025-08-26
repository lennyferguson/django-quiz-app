from django.contrib import admin
from .models import Quiz, Question, QuizAttempt

@admin.register(Quiz)
class QuizAdmin(admin.ModelAdmin):
    list_display = ('topic', 'created_at', 'question_count')
    search_fields = ('topic',)
    list_filter = ('created_at',)
    
    def question_count(self, obj):
        return obj.question_set.count()
    question_count.short_description = 'Questions'

@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):
    list_display = ('quiz', 'question_text', 'correct_answer')
    list_filter = ('quiz',)
    search_fields = ('question_text', 'quiz__topic')

@admin.register(QuizAttempt)
class QuizAttemptAdmin(admin.ModelAdmin):
    list_display = ('quiz', 'score', 'total_questions', 'percentage', 'created_at')
    list_filter = ('quiz', 'created_at')
    readonly_fields = ('score', 'total_questions', 'user_answers')
    
    def percentage(self, obj):
        return f"{obj.get_percentage():.1f}%"
    percentage.short_description = 'Score %'
