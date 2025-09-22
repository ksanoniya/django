from django.db import models


class student(models.Model):
    # id = models.AutoField()
    name = models.CharField()
    age = models.IntegerField()
    city = models.TextField()
