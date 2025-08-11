from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse
from Test.Test.models import QuestionType, Question, StudentResponse, QuizSession  # Absolute import
import uuid


def home(request):
    """Home page where users can start the quiz"""
    return render(request, 'home.html')

def start_quiz(request):
    """Start a new quiz session"""
    if request.method == 'POST':
        student_name = request.POST.get('student_name', '').strip()
        
        # Create a new quiz session
        session_key = str(uuid.uuid4())
        quiz_session = QuizSession.objects.create(
            session_key=session_key,
            student_name=student_name,
            total_questions=8
        )
        
        # Store session key in browser session
        request.session['quiz_session_key'] = session_key
        request.session['current_question_index'] = 0
        
        # Get random questions
        questions = Question.get_random_questions_by_type(questions_per_type=2)
        request.session['question_ids'] = [q.id for q in questions]
        
        return redirect('quiz_question')
    
    return redirect('home')

def quiz_question(request):
    """Display current question"""
    session_key = request.session.get('quiz_session_key')
    if not session_key:
        return redirect('home')
    
    current_index = request.session.get('current_question_index', 0)
    question_ids = request.session.get('question_ids', [])
    
    if current_index >= len(question_ids):
        return redirect('quiz_results')
    
    question = get_object_or_404(Question, id=question_ids[current_index])
    
    context = {
        'question': question,
        'question_number': current_index + 1,
        'total_questions': len(question_ids),
    }
    
    return render(request, 'question.html', context)

def submit_answer(request):
    """Handle answer submission"""
    if request.method == 'POST':
        session_key = request.session.get('quiz_session_key')
        current_index = request.session.get('current_question_index', 0)
        question_ids = request.session.get('question_ids', [])
        
        if not session_key or current_index >= len(question_ids):
            return redirect('home')
        
        question = get_object_or_404(Question, id=question_ids[current_index])
        selected_answer = request.POST.get('selected_answer')
        
        # Check if answer is correct
        is_correct = selected_answer == question.correct_answer
        
        # Save student response
        quiz_session = get_object_or_404(QuizSession, session_key=session_key)
        StudentResponse.objects.create(
            session_key=session_key,
            student_name=quiz_session.student_name,
            question=question,
            selected_answer=selected_answer,
            is_correct=is_correct
        )
        
        # Update quiz session
        quiz_session.questions_answered += 1
        if is_correct:
            quiz_session.correct_answers += 1
        quiz_session.save()
        
        # Move to next question
        request.session['current_question_index'] = current_index + 1
        
        if current_index + 1 >= len(question_ids):
            # Quiz completed
            quiz_session.is_completed = True
            quiz_session.score_percentage = (quiz_session.correct_answers / quiz_session.total_questions) * 100
            quiz_session.save()
            return redirect('quiz_results')
        else:
            return redirect('quiz_question')
    
    return redirect('home')

def quiz_results(request):
    """Display quiz results"""
    session_key = request.session.get('quiz_session_key')
    if not session_key:
        return redirect('home')
    
    quiz_session = get_object_or_404(QuizSession, session_key=session_key)
    student_responses = StudentResponse.objects.filter(session_key=session_key)
    
    context = {
        'quiz_session': quiz_session,
        'student_responses': student_responses,
    }
    
    return render(request, 'results.html', context)
