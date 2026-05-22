from django.shortcuts import redirect, render
from django.urls import reverse

from .models import Question


SESSION_KEY = "quiz_answers"


def _question_payload(question):
    return {
        "id": question.id,
        "text": question.text,
        "category": question.category,
        "difficulty": question.difficulty,
        "answers": [{"id": answer.id, "text": answer.text} for answer in question.answers.all()],
    }


def home(request):
    return render(
        request,
        "quiz_app/home.html",
        {"question_count": Question.objects.count()},
    )


def quiz(request):
    questions = Question.objects.prefetch_related("answers").all()
    if not questions:
        return render(request, "quiz_app/empty.html")

    if request.method == "POST":
        answers = {
            key.replace("question_", ""): value
            for key, value in request.POST.items()
            if key.startswith("question_")
        }
        request.session[SESSION_KEY] = answers
        return redirect(reverse("quiz_app:result"))

    request.session.pop(SESSION_KEY, None)
    return render(
        request,
        "quiz_app/quiz.html",
        {
            "questions": [_question_payload(question) for question in questions],
            "total_questions": questions.count(),
        },
    )


def result(request):
    submitted_answers = request.session.get(SESSION_KEY)
    if submitted_answers is None:
        return redirect(reverse("quiz_app:quiz"))

    questions = Question.objects.prefetch_related("answers").all()
    result_rows = []
    score = 0

    for question in questions:
        selected_answer_id = submitted_answers.get(str(question.id))
        correct_answer = question.answers.get(is_correct=True)
        selected_answer = None

        if selected_answer_id:
            selected_answer = question.answers.filter(id=selected_answer_id).first()

        is_correct = selected_answer is not None and selected_answer.id == correct_answer.id
        if is_correct:
            score += 1

        result_rows.append(
            {
                "question": question,
                "selected_answer": selected_answer,
                "correct_answer": correct_answer,
                "is_correct": is_correct,
            }
        )

    total = questions.count()
    percentage = round((score / total) * 100) if total else 0

    return render(
        request,
        "quiz_app/result.html",
        {
            "results": result_rows,
            "score": score,
            "total": total,
            "percentage": percentage,
        },
    )


def restart_quiz(request):
    request.session.pop(SESSION_KEY, None)
    return redirect(reverse("quiz_app:quiz"))
