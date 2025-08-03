from django.db import models


class Guide(models.Model):
    full_name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    experience = models.CharField(max_length=50)
    id_type = models.CharField(max_length=50)
    id_document = models.FileField(upload_to='guides/id_docs/')
    profile_image = models.ImageField(upload_to='guides/profiles/', blank=True, null=True)
    ai_hint = models.CharField(max_length=255, blank=True)

    def __str__(self):
        return self.full_name


class TrekLeader(models.Model):
    full_name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    experience = models.CharField(max_length=50)
    id_type = models.CharField(max_length=50)
    id_document = models.FileField(upload_to='leaders/id_docs/')
    profile_image = models.ImageField(upload_to='leaders/profiles/', blank=True, null=True)
    ai_hint = models.CharField(max_length=255, blank=True)

    def __str__(self):
        return self.full_name


class Trek(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    trek_image = models.ImageField(upload_to='treks/images/', blank=True, null=True)
    ai_hint = models.CharField(max_length=255, blank=True)

    def __str__(self):
        return self.name
from django.db import models

class Reminder(models.Model):
    trek = models.ForeignKey(Trek, on_delete=models.CASCADE)
    leader = models.ForeignKey(TrekLeader, on_delete=models.SET_NULL, null=True, blank=True)
    guide_name = models.CharField(max_length=100)
    start_date = models.DateField()
    end_date = models.DateField()
    registration_closes = models.DateField()

    def __str__(self):
        return f"{self.trek.name} - {self.leader.full_name}"
