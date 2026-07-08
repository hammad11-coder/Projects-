import random

from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import get_object_or_404, redirect, render

from .models import Quiz, QuizAttempt


def home(request):
    quizzes = Quiz.objects.all()
    return render(request, "quiz/home.html", {"quizzes": quizzes})


def register(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, "Account created successfully! Welcome aboard.")
            return redirect("home")
    else:
        form = UserCreationForm()
    return render(request, "registration/register.html", {"form": form})


@login_required
def start_quiz(request, quiz_id):
    quiz = get_object_or_404(Quiz, id=quiz_id)
    question_ids = list(quiz.questions.values_list("id", flat=True))
    random.shuffle(question_ids)  # randomize question order per attempt
    request.session[f"quiz_{quiz_id}_order"] = question_ids
    return redirect("take_quiz", quiz_id=quiz_id)


@login_required
def take_quiz(request, quiz_id):
    quiz = get_object_or_404(Quiz, id=quiz_id)
    order = request.session.get(f"quiz_{quiz_id}_order")
    if not order:
        return redirect("start_quiz", quiz_id=quiz_id)

    questions = []
    for qid in order:
        q = quiz.questions.get(id=qid)
        choices = list(q.choices.all())
        random.shuffle(choices)  # randomize choice/option order too
        questions.append({"question": q, "choices": choices})

    return render(request, "quiz/take_quiz.html", {"quiz": quiz, "questions": questions})


@login_required
def submit_quiz(request, quiz_id):
    quiz = get_object_or_404(Quiz, id=quiz_id)
    if request.method != "POST":
        return redirect("take_quiz", quiz_id=quiz_id)

    questions = quiz.questions.all()
    score = 0
    total = questions.count()
    detailed = []

    for q in questions:
        selected_id = request.POST.get(f"question_{q.id}")
        correct_choice = q.choices.filter(is_correct=True).first()
        is_correct = False
        if selected_id and correct_choice and int(selected_id) == correct_choice.id:
            score += 1
            is_correct = True
        detailed.append({
            "question": q,
            "selected_id": int(selected_id) if selected_id else None,
            "correct_choice": correct_choice,
            "is_correct": is_correct,
        })

    attempt = QuizAttempt.objects.create(
        user=request.user, quiz=quiz, score=score, total_questions=total
    )

    request.session.pop(f"quiz_{quiz_id}_order", None)

    return render(request, "quiz/result.html", {
        "quiz": quiz, "attempt": attempt, "detailed": detailed,
    })


@login_required
def my_attempts(request):
    attempts = request.user.attempts.select_related("quiz").all()
    return render(request, "quiz/my_attempts.html", {"attempts": attempts})
