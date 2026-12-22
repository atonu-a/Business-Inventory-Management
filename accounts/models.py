from django.db import models
from django.contrib.auth.models import AbstractUser


class Company(models.Model):
    name = models.CharField(max_length=200)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self) -> str:
        return self.name
    

class User(AbstractUser):
    ROLE_CHOICES = (
        ('admin', 'Admin'),
        ('manager', 'Manager'),
        ('employee','Employee'),
    )
    
    # The built-in createsuperuser command does not collect custom foreign keys.
    # A null company lets it create a global superuser; regular users should be
    # assigned to a company by the application's user creation flow.
    company = models.ForeignKey(Company, on_delete=models.CASCADE, null=True, blank=True)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='employee')
    email = models.EmailField(max_length=20)
    
    def __str__(self) -> str:
        return self.username
