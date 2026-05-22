from django.db import models


class Question(models.Model):
    BEGINNER = "Beginner"
    INTERMEDIATE = "Intermediate"

    DIFFICULTY_CHOICES = [
        (BEGINNER, "Beginner"),
        (INTERMEDIATE, "Intermediate"),
    ]

    text = models.CharField(max_length=255, unique=True)
    category = models.CharField(max_length=80)
    difficulty = models.CharField(max_length=20, choices=DIFFICULTY_CHOICES)
    explanation = models.TextField(blank=True)

    class Meta:
        ordering = ["id"]

    def __str__(self):
        return self.text


class Answer(models.Model):
    question = models.ForeignKey(Question, related_name="answers", on_delete=models.CASCADE)
    text = models.CharField(max_length=255)
    is_correct = models.BooleanField(default=False)

    class Meta:
        ordering = ["id"]

    def __str__(self):
        return self.text
