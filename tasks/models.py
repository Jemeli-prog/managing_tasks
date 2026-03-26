from django.db import models
from django.conf import settings

class Tasks(models.Model):
    STATUS_CHOICES = [
        ('PENDING','Pending'), 
        ('IN_PROGRESS','In Progress'), 
        ('COMPLETED','Completed')]

    title = models.CharField(max_length= 30)
    description = models.TextField(max_length=64)
    status = models.CharField(max_length=20, choices = STATUS_CHOICES,default = 'PENDING')
    deadline = models.DateField()
    created_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete = models.CASCADE,related_name='created_tasks')
    assigned__to = models.ForeignKey(settings.AUTH_USER_MODEL,on_delete = models.CASCADE, related_name = 'tasks')
    created_at = models.DateTimeField(auto_now_add=True)
    

