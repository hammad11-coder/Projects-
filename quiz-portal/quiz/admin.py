from django.contrib import admin
from .models import Quiz, Question, Choice, QuizAttempt


class ChoiceInline(admin.TabularInline):
    model = Choice
    extra = 3


class QuestionAdmin(admin.ModelAdmin):
    inlines = [ChoiceInline]
    list_display = ("text", "quiz")


class QuestionInline(admin.TabularInline):
    model = Question
    extra = 1
    show_change_link = True


class QuizAdmin(admin.ModelAdmin):
    inlines = [QuestionInline]
    list_display = ("title", "question_count", "time_limit_minutes", "created_at")


admin.site.register(Quiz, QuizAdmin)
admin.site.register(Question, QuestionAdmin)
admin.site.register(QuizAttempt)
