from django.db import models

# Create your models here.
class PersonalInfo(models.Model):
    name = models.CharField(max_length=20)
    image = models.ImageField(upload_to='photos/',default='image-upload')
    welcome_text = models.TextField()
    aspiration = models.TextField()

    def __str__(self):
        return self.name
    
class Skills(models.Model):
    icon = models.ImageField(upload_to='icons/')
    title = models.CharField(max_length=20)
    tools = models.TextField()

    def __str__(self):
        return self.title