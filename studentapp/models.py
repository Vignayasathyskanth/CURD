from django.db import models

class Student(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phoneno = models.CharField(max_length=15)
    password = models.CharField(max_length=100)

    class Meta:
        db_table = 'student'