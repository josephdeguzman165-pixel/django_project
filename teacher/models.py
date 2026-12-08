from django.db import models


class Teacher(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    subject = models.CharField(max_length=100)
    department = models.CharField(max_length=100)


    @property
    def name(self):
        return f"{self.first_name} {self.last_name}".strip()

    @property
    def teacher_id(self):
        return f"23-TC-{self.pk:04d}" if self.pk is not None else ""

    def __str__(self):
        return self.name
