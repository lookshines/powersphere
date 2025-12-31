from django.db import models

# Create your models here.
class ContactMessages(models.Model):
    
    fullname = models.CharField(max_length=100)
    email = models.EmailField(max_length=100)
    phone = models.CharField(max_length=14,)
    subject = models.CharField(max_length=100)
    message = models.TextField(max_length=5000)
    
    def __str__(self):
        return self.fullname