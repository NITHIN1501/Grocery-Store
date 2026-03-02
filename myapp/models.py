from django.db import models

class Grocery(models.Model):
    Items=models.CharField(max_length=100)
    Quantity=models.CharField(max_length=100)
    Price=models.IntegerField()
    image=models.ImageField(upload_to='grocerys',null=True,blank=True)
   
    
    def __str__(self):
        return self.Items
