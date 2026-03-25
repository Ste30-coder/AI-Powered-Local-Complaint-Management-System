from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    IS_AUTHORITY = (
        (False, 'Normal User'),
        (True, 'Authority'),
    )
    is_authority = models.BooleanField(default=False, choices=IS_AUTHORITY)
    phone_number = models.CharField(max_length=15, blank=True, null=True)

    def __str__(self):
        return f"{self.username} ({'Authority' if self.is_authority else 'User'})"

class Department(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name

class Complaint(models.Model):
    STATUS_CHOICES = (
        ('OPEN', 'Open'),
        ('IN_PROGRESS', 'In Progress'),
        ('RESOLVED', 'Resolved'),
    )
    
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='complaints')
    description = models.TextField()
    photo = models.ImageField(upload_to='complaints/%Y/%m/%d/')
    latitude = models.DecimalField(max_digits=9, decimal_places=6)
    longitude = models.DecimalField(max_digits=9, decimal_places=6)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='OPEN')
    department = models.ForeignKey(Department, on_delete=models.SET_NULL, null=True, blank=True)
    
    # AI generated fields
    yolo_verified = models.BooleanField(default=False)
    yolo_labels = models.JSONField(default=list)  # Labels detected by YOLO
    sentiment_score = models.FloatField(default=0.0)
    urgency_tag = models.IntegerField(default=1) # 1-5
    
    priority_score = models.FloatField(default=0.0)
    
    votes = models.PositiveIntegerField(default=0)
    upvoted_by = models.ManyToManyField(User, related_name='upvoted_complaints', blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def calculate_priority(self):
        # Priority = (Votes x 0.4) + (Sentiment Score x 0.3) + (Urgency Tag x 0.3)
        # Assuming Urgency Tag is normalized to 0-1 (e.g., tag/5)
        self.priority_score = (self.votes * 0.4) + (self.sentiment_score * 0.3) + ((self.urgency_tag / 5.0) * 10 * 0.3)
        self.save()

    def __str__(self):
        return f"Complaint {self.id} - {self.status}"

class ResolutionProof(models.Model):
    complaint = models.OneToOneField(Complaint, on_delete=models.CASCADE, related_name='resolution_proof')
    after_photo = models.ImageField(upload_to='resolutions/%Y/%m/%d/')
    comments = models.TextField(blank=True)
    resolved_at = models.DateTimeField(auto_now_add=True)
    resolved_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='resolved_complaints')

    def __str__(self):
        return f"Resolution for Complaint {self.complaint.id}"
