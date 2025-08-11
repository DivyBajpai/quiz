from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('start/', views.start_quiz, name='start_quiz'),
    path('question/', views.quiz_question, name='quiz_question'),
    path('submit/', views.submit_answer, name='submit_answer'),
    path('results/', views.quiz_results, name='quiz_results'),
]
