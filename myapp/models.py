from django.db import models
from django.urls import reverse

# Create your models here

class Product(models.Model):
    
    ProductName=models.CharField(max_length=30)
    ProductDescription=models.CharField(max_length=50)
    ProductPrice=models.IntegerField()
    ProductImage=models.ImageField(upload_to='images/')

    def get_absolute_url(self):
       return reverse('ProductList')

    