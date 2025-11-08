from django.db import models

class Department(models.Model):
    name = models.CharField(max_length=50,null=False)
    location = models.CharField(max_length=100)
    def __str__(self):
        return self.name
class Role(models.Model):
    name = models.CharField(max_length=50, null=False)
    def __str__(self):
        return self.name
class Employee(models.Model):
    fst_name = models.CharField(max_length=20, null=False)
    lst_name = models.CharField(max_length=15)
    dept = models.ForeignKey(Department, on_delete=models.CASCADE)
    salary = models.IntegerField(default=0)
    bonus = models.IntegerField(default=0)
    role = models.ForeignKey(Role, on_delete=models.CASCADE)
    phone = models.IntegerField(default=0)
    hire_date = models.DateField()
    def __str__(self):
        return f"Name: {self.fst_name} {self.lst_name} Phone: {self.phone}"