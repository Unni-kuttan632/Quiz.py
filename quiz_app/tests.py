from django.test import TestCase
from django.urls import reverse

from .models import Question


class QuizAppTests(TestCase):
    fixtures = []

    def test_seeded_questions_have_expected_shape(self):
        self.assertEqual(Question.objects.count(), 30)

        for question in Question.objects.prefetch_related("answers"):
            self.assertEqual(question.answers.count(), 4)
            self.assertEqual(question.answers.filter(is_correct=True).count(), 1)

    def test_home_and_quiz_pages_load(self):
        home_response = self.client.get(reverse("quiz_app:home"))
        quiz_response = self.client.get(reverse("quiz_app:quiz"))

        self.assertEqual(home_response.status_code, 200)
        self.assertEqual(quiz_response.status_code, 200)
        self.assertContains(quiz_response, "Question 1/30")

    def test_result_scores_submitted_answers(self):
        answers = {}
        for question in Question.objects.prefetch_related("answers"):
            answers[f"question_{question.id}"] = str(question.answers.get(is_correct=True).id)

        response = self.client.post(reverse("quiz_app:quiz"), data=answers, follow=True)

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "30/30")
        self.assertContains(response, "100% score")
