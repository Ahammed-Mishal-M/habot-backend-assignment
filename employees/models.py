from django.db import models

class Employee(models.Model):
    # Requirement: name (String, required)
    name = models.CharField(max_length=100)
    
    # Requirement: email (Email field, required and unique)
    email = models.EmailField(unique=True)
    
    # Requirement: department (String, optional)
    department = models.CharField(max_length=100, blank=True, null=True)
    
    # Requirement: role (String, optional)
    role = models.CharField(max_length=100, blank=True, null=True)
    
    # Requirement: date_joined (Date, auto-generated on creation)
    date_joined = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.name