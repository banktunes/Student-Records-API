from django.db import models

class Student(models.Model):
    name = models.CharField(max_length=120)
    level = models.CharField(max_length=10)
    course = models.CharField(max_length=120)

    def __str__(self):
        return f"{self.name} ({self.level})"