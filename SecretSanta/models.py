from django.db import models

# Create your models here.

class Credentials(models.Model):
    uid = models.CharField(max_length=20, unique=True)
    family = models.IntegerField()
    password = models.CharField(max_length=128)

class Pool(models.Model):
    name = models.CharField(max_length=20, unique=True)
    family = models.IntegerField()
    picked = models.IntegerField(default=0)

class Pioche(models.Model):
    piocheur = models.ForeignKey(Credentials, on_delete=models.CASCADE)
    target = models.ForeignKey(Pool, on_delete=models.CASCADE)
    