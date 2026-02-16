from django.db import models

# Create your models here.

class Topic(models.Model):
    Topic_Name=models.CharField(max_length=100,primary_key=True)
    
    def __str__(self):
        return str(self.Topic_Name)

class Webpage(models.Model):
    Topic_Name=models.ForeignKey(Topic,on_delete=models.CASCADE)
    Name=models.CharField(max_length=25,null=False)
    Url=models.URLField()
    def __str__(self):
        return str(self.Name)
    
class AccessRecord(models.Model):
    Name=models.ForeignKey(Webpage,on_delete=models.CASCADE)
    Author=models.CharField(max_length=50,null=False)
    date=models.DateField()