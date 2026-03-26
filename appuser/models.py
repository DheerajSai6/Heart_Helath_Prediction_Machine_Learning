from django.db import models

# Create your models here.

class User(models.Model):
    User_id = models.AutoField(primary_key=True)
    First_name= models.CharField(max_length=100,null=True)
    Last_name= models.CharField(max_length=100,null=True)
    Image= models.FileField(upload_to='Images/user',null=True)
    Email= models.EmailField(max_length=50,null=True)
    Address= models.CharField(max_length=150,null=True)
    Age= models.IntegerField(null=True)
    Phone=models.TextField(null=True)
    Password=models.CharField(max_length=30,null=True)
    User_status = models.CharField(default='pending',max_length=100,null=True)
    class Meta:
        db_table = 'user_details'

class User2(models.Model):
    User2_id = models.AutoField(primary_key=True)
    cf1= models.CharField(max_length=100,null=True)
    cf2= models.CharField(max_length=100,null=True)
    cf3= models.CharField(max_length=100,null=True)
    cf4= models.CharField(max_length=100,null=True)
    cf5= models.CharField(max_length=100,null=True)
    cf6= models.CharField(max_length=100,null=True)
    cf7=models.CharField(max_length=100,null=True)
    cf8=models.CharField(max_length=100,null=True)
    cf9=models.CharField(max_length=100,null=True)
    cf10=models.CharField(max_length=100,null=True)
    cf11=models.CharField(max_length=100,null=True)
    class Meta:
        db_table = 'field_details'