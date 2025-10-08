from django.db import models
from django.db import models
from django.contrib.auth.models import User

class CollegeInfo(models.Model):
    name = models.CharField(max_length=200, default="Your College Name")
    logo = models.ImageField(upload_to='logos/', blank=True, null=True)
    address = models.TextField(blank=True)
    phone = models.CharField(max_length=20, blank=True)
    email = models.EmailField(blank=True)
    website = models.URLField(blank=True)
    
    class Meta:
        verbose_name = "College Information"
        verbose_name_plural = "College Information"
    
    def __str__(self):
        return self.name

class Notice(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    is_important = models.BooleanField(default=False, help_text="Mark as important notice")
    created_by = models.ForeignKey(User, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_active = models.BooleanField(default=True)
    
    class Meta:
        ordering = ['-created_at']
        verbose_name = "Notice"
        verbose_name_plural = "Notices"
    
    def __str__(self):
        return self.title
# Create your models here.
