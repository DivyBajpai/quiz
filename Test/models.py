import random
from django.db import models

# Choices for the correct_answer field in Question model
ANSWER_CHOICES = [
    ('A', 'Option A'),
    ('B', 'Option B'),
    ('C', 'Option C'),
    ('D', 'Option D'),
]

class QuestionType(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class Question(models.Model):
    question_type = models.ForeignKey(QuestionType, on_delete=models.CASCADE)
    question_text = models.TextField()
    option_a = models.CharField(max_length=255)
    option_b = models.CharField(max_length=255) 
    option_c = models.CharField(max_length=255)
    option_d = models.CharField(max_length=255)
    correct_answer = models.CharField(max_length=1, choices=ANSWER_CHOICES)
    difficulty_level = models.IntegerField(default=1)
    is_active = models.BooleanField(default=True)

    @classmethod
    def get_random_questions_by_type(cls, questions_per_type=2):
        question_types = QuestionType.objects.all()
        selected_questions = []
        
        for question_type in question_types:
            # Retrieve active questions for this type in random order
            type_questions = cls.objects.filter(
                question_type=question_type, 
                is_active=True
            ).order_by('?')
            
            # Select specified number of questions from this type
            type_selected = list(type_questions[:questions_per_type])
            selected_questions.extend(type_selected)
        
        # Shuffle the final list to mix questions from different types
        random.shuffle(selected_questions)
        return selected_questions

    def __str__(self):
        # Return the first 50 chars of question for display
        return self.question_text[:50]


class StudentResponse(models.Model):
    session_key = models.CharField(max_length=40)
    student_name = models.CharField(max_length=100, blank=True)
    question = models.ForeignKey(Question, on_delete=models.CASCADE)
    selected_answer = models.CharField(max_length=1)
    is_correct = models.BooleanField()
    answered_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Response by {self.student_name or 'Anonymous'} to QID {self.question.id}"


class QuizSession(models.Model):
    session_key = models.CharField(max_length=40, unique=True)
    student_name = models.CharField(max_length=100, blank=True)
    total_questions = models.IntegerField(default=8)
    questions_answered = models.IntegerField(default=0)
    correct_answers = models.IntegerField(default=0)
    is_completed = models.BooleanField(default=False)
    score_percentage = models.FloatField(default=0.0)

    def __str__(self):
        return f"Session {self.session_key} - {self.student_name or 'Anonymous'}"
