from django.db import models

class Company(models.Model):
    name = models.CharField(max_length=100),
    description = models.TextField(max_length=200),
    founder_year = models.DateTimeField(auto_now_add=True),
    email = models.EmailField(blank=True)

class Building(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True, null=True)
    views = models.IntegerField(default=True)
    address = models.CharField(max_length=200)
    floors = models.IntegerField(max_length=100)
    build_year = models.IntegerField(max_length=9000)
