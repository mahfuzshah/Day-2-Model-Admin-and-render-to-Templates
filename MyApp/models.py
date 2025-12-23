from django.db import models

class Student(models.Model):
    Name=models.CharField(max_length=100,null=True)
    Email=models.CharField(max_length=150,null=True)
    Phone=models.CharField(max_length=20,null=True)
    Subject=models.CharField(max_length=100,null=True)

class Contact(models.Model):
    Name=models.CharField(max_length=100,null=True)
    Email=models.CharField(max_length=150,null=True)
    Phone=models.CharField(max_length=20,null=True)
    Description=models.TextField(max_length=500,null=True)

class Teacher(models.Model):
    Name=models.CharField(max_length=100,null=True)
    Email=models.CharField(max_length=150,null=True)
    Phone=models.CharField(max_length=20,null=True)
    Degination=models.CharField(max_length=200,null=True)
    Salary=models.IntegerField(null=True)

class Employee(models.Model):
    Name=models.CharField(max_length=100,null=True)
    Email=models.CharField(max_length=150,null=True)
    Phone=models.CharField(max_length=20,null=True)
    Degination=models.CharField(max_length=200,null=True)
    Salary=models.IntegerField(null=True)
