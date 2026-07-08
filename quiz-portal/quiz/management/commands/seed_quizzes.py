from django.core.management.base import BaseCommand

from quiz.models import Choice, Question, Quiz


class Command(BaseCommand):
    help = "Seeds the database with sample quizzes, questions, and choices."

    def handle(self, *args, **options):
        if Quiz.objects.exists():
            self.stdout.write(self.style.WARNING("Quizzes already exist. Skipping seed."))
            return

        data = [
            {
                "title": "Python Basics",
                "description": "Test your fundamental Python knowledge.",
                "time_limit_minutes": 10,
                "questions": [
                    {
                        "text": "What is the output of print(2 ** 3)?",
                        "choices": [("6", False), ("8", True), ("9", False), ("Error", False)],
                    },
                    {
                        "text": "Which keyword is used to define a function in Python?",
                        "choices": [("func", False), ("def", True), ("function", False), ("lambda", False)],
                    },
                    {
                        "text": "Which data type is immutable in Python?",
                        "choices": [("list", False), ("dict", False), ("tuple", True), ("set", False)],
                    },
                ],
            },
            {
                "title": "AI & Machine Learning Fundamentals",
                "description": "Core concepts every AI student should know.",
                "time_limit_minutes": 15,
                "questions": [
                    {
                        "text": "What does 'overfitting' mean in machine learning?",
                        "choices": [
                            ("Model performs well on new data only", False),
                            ("Model learns training data too well, including noise", True),
                            ("Model has too few parameters", False),
                            ("Model trains too quickly", False),
                        ],
                    },
                    {
                        "text": "Which algorithm is commonly used for classification?",
                        "choices": [
                            ("Linear Regression", False),
                            ("K-Means Clustering", False),
                            ("Logistic Regression", True),
                            ("PCA", False),
                        ],
                    },
                    {
                        "text": "What is backpropagation used for?",
                        "choices": [
                            ("Data preprocessing", False),
                            ("Updating neural network weights via gradients", True),
                            ("Splitting the dataset", False),
                            ("Feature scaling", False),
                        ],
                    },
                ],
            },
        ]

        for quiz_data in data:
            quiz = Quiz.objects.create(
                title=quiz_data["title"],
                description=quiz_data["description"],
                time_limit_minutes=quiz_data["time_limit_minutes"],
            )
            for q in quiz_data["questions"]:
                question = Question.objects.create(quiz=quiz, text=q["text"])
                for choice_text, is_correct in q["choices"]:
                    Choice.objects.create(question=question, text=choice_text, is_correct=is_correct)

        self.stdout.write(self.style.SUCCESS("Sample quizzes seeded successfully!"))
