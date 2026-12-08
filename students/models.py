from django.db import models

# Create your models here.
class Student(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    age = models.IntegerField()
    course = models.CharField(max_length=100)
    email = models.EmailField(unique=True, default="example@gmail.com")
    @property
    def name(self):
        return f"{self.first_name} {self.last_name}".strip()

    @property
    def student_id(self):
        return f"23-SC-{self.pk:04d}" if self.pk is not None else ""

    def __str__(self):
        return self.name
