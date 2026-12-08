from django.contrib.auth.models import AbstractUser
from django.db import models

# Create your models here.
class User(AbstractUser):
    email=models.EmailField(unique=True)
    telegram_chat_id=models.CharField(max_length=100,blank=True,null=True,unique=True)
    oauth_provider=models.CharField(max_length=50,blank=True,null=True)
    oauth_uid=models.CharField(max_length=255,blank=True,null=True)
    
    def __str__(self):
        return self.username


# Create your models here.
