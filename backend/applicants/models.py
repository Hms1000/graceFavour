from django.db import models

# Create your models here.
class Applicant(models.Model):
    fullname = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    email_verified_time = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.fullname
