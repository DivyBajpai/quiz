from django.contrib import admin
from .models import QuestionType, Question, StudentResponse, QuizSession

admin.site.register(QuestionType)
admin.site.register(Question)
admin.site.register(StudentResponse)
admin.site.register(QuizSession)
