from django.contrib.auth.models import User
from django.db import models


class Todo(models.Model):
  class Status(models.TextChoices):
    PENDING = 'PENDING', 'Pending'
    IN_PROGRESS = 'IN_PROGRESS', 'In Progress'
    COMPLETED = 'COMPLETED', 'Completed'

  user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='todos')
  title = models.CharField(max_length=255)
  description = models.TextField(blank=True, null=True)
  status = models.CharField(max_length=20, choices=Status.choices, default=Status.PENDING)
  due_date = models.DateTimeField(blank=True, null=True)
  created_at = models.DateTimeField(auto_now_add=True)
  updated_at = models.DateTimeField(auto_now=True)

  def __str__(self):
    return f'{self.title} - {self.user.username}'