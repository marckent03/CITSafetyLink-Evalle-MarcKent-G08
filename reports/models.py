from django.db import models
from django.conf import settings

class IncidentReport(models.Model):
    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Investigating', 'Investigating'),
        ('Resolved', 'Resolved'),
    ]
    
    # ForeignKey linking to your CustomUser model
    reporter = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='reports')
    title = models.CharField(max_length=100)
    description = models.TextField()
    location = models.CharField(max_length=150)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Pending')
    is_public = models.BooleanField(default=False, help_text="Check to allow other students to see this report.")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title} - {self.status}"