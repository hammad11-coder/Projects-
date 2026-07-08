# Student Quiz Portal (Django)

A full-stack web application for creating and taking multiple-choice quizzes, built with Django. Supports user authentication, randomized question/option order per attempt, automatic grading, and per-user score history.

## Features

- **Authentication** — register, login, logout using Django's built-in auth system.
- **Quiz taking** — question order and answer-choice order are independently randomized on every attempt, reducing answer-sharing between students.
- **Automatic grading** — answers are graded server-side on submission; correctness is never trusted from the client.
- **Score tracking** — every attempt is saved with a timestamp; users can view their full quiz history and percentage score on a dedicated page.
- **Admin panel** — quizzes, questions, and choices can be managed through Django's admin interface with inline editing (add/edit questions and their choices from a single screen).
- **Seed command** — `python manage.py seed_quizzes` populates the database with sample quizzes so the app is demo-ready immediately after setup.

## Tech Stack

Python, Django, SQLite (dev), Bootstrap 5

## Architecture

```
quizportal/          # project settings, root URLs
quiz/
  models.py           # Quiz, Question, Choice, QuizAttempt
  views.py             # home, register, start_quiz, take_quiz, submit_quiz, my_attempts
  urls.py
  admin.py             # inline admin for quizzes/questions/choices
  management/commands/seed_quizzes.py
  templates/
    quiz/               # home, take_quiz, result, my_attempts
    registration/        # login, register
```

**Randomization approach:** on `start_quiz`, question IDs are shuffled and stored in the session; `take_quiz` renders questions in that stored order and additionally shuffles each question's choice order at render time. Grading in `submit_quiz` matches submitted choice IDs against the database's `is_correct` flag, independent of display order — so shuffling never affects grading correctness.

## How to Run

```bash
pip install -r requirements.txt
python manage.py migrate
python manage.py seed_quizzes      # loads 2 sample quizzes (Python Basics, AI/ML Fundamentals)
python manage.py createsuperuser   # optional, for /admin access
python manage.py runserver
```

Visit `http://127.0.0.1:8000/` — register an account, take a quiz, and check `My Attempts` for score history.

## Tested Flow

This project was verified end-to-end: user registration → login → quiz start (randomized order confirmed differing across attempts) → answer submission → server-side grading → score history page. All passed on a clean database.

## Possible Extensions

- Timer enforcement (currently `time_limit_minutes` is stored but not enforced client-side)
- Quiz categories/tags and difficulty levels
- Leaderboard per quiz
- REST API (Django REST Framework) for a decoupled frontend
