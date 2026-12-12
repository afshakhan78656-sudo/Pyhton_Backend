from django.db import models
from django.utils import timezone

# Create your models here.
class User(models.Model):
    name=models.CharField(max_length=100)
    email=models.EmailField(max_length=100)
    mobile=models.CharField(max_length=15)
    password=models.CharField(max_length=100)
    oldpassword=models.CharField(max_length=100)
    profile=models.ImageField(default="",upload_to="profile/")
    usertype=models.CharField(max_length=10,default='customer')
    
    def __str__(self):
        return f"{self.name}"
    
class CustomerProfile(models.Model):
    user=models.ForeignKey(User,on_delete=models.CASCADE)
    name=models.CharField(max_length=100)
    phone=models.CharField(max_length=15)
    photo=models.ImageField(default="",upload_to="profile/")
    
    def __str__(self):
        return f"{self.name}"
    
class Restaurants(models.Model):
    name=models.CharField(max_length=100)
    location=models.CharField(max_length=100)
    desc=models.TextField()
    image=models.ImageField(default="",upload_to="restaurants/")
    isactive=models.BooleanField(default=True)
    
    def __str__(self):
        return f"{self.name}"
    
class MenuItem(models.Model):
    restaurant=models.ForeignKey(Restaurants,on_delete=models.CASCADE)
    name=models.CharField(max_length=100)
    desc=models.TextField()
    price=models.IntegerField()
    image=models.ImageField(default="",upload_to="menuitems/")
    isactive=models.BooleanField(default=True)
    
    def __str__(self):
        return f"{self.name}"
    
class Order(models.Model):
    user=models.ForeignKey(User,on_delete=models.CASCADE)
    restaurant=models.ForeignKey(Restaurants,on_delete=models.CASCADE)
    total=models.IntegerField()
    status=models.CharField(max_length=20,default='pending')
    ttime=models.DateTimeField(default=timezone.now)
    
    def __str__(self):
        return f"{self.id}"
    
class OrderItem(models.Model):
    order=models.ForeignKey(Order,on_delete=models.CASCADE)
    menuitem=models.ForeignKey(MenuItem,on_delete=models.CASCADE)
    qty=models.IntegerField()
    price=models.IntegerField()
    
    def __str__(self):
        return f"{self.menuitem.name}"
    
