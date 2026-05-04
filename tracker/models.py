from django.db import models

# Create your models here.
from django.db import models

class Transaction(models.Model):
    TYPE_CHOICES = [
        ('Income', 'Income'),
        ('Expense', 'Expense'),
    ]

    amount = models.FloatField()
    category = models.CharField(max_length=50)
    type = models.CharField(max_length=10, choices=TYPE_CHOICES)
    date = models.DateField()

    def __str__(self):
        return f"{self.type} - {self.amount}"
    
    CATEGORY_CHOICES = [
    ('Food', 'Food'),
    ('Salary', 'Salary'),
    ('Travel', 'Travel'),
]

from django.db import models

CATEGORY_CHOICES = [
    ('Food', 'Food'),
    ('Salary', 'Salary'),
    ('Travel', 'Travel'),
]

class Transaction(models.Model):
    amount = models.FloatField()
    category = models.CharField(max_length=100, choices=CATEGORY_CHOICES)
    type = models.CharField(max_length=10)
    date = models.DateField()