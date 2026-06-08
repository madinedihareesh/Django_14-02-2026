from django.db import models

# Create your models here.
class Posts(models.Model):
    title=models.CharField(max_length=200)
    dis=models.TextField()
    cdate=models.DateField(auto_now=True)
    imageurl=models.TextField(default='sampleurl')
