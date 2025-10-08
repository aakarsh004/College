from django.db import models

class Internship(models.Model):
    INTERNSHIP_TYPES = [
        ('paid', 'Paid'),
        ('unpaid', 'Unpaid'),
        ('stipend', 'Stipend Based'),
    ]
    
    company_name = models.CharField(max_length=200)
    position = models.CharField(max_length=200)
    internship_type = models.CharField(max_length=20, choices=INTERNSHIP_TYPES)
    description = models.TextField()
    requirements = models.TextField(help_text="Skills and qualifications required")
    location = models.CharField(max_length=100)
    duration = models.CharField(max_length=50, help_text="e.g., 3 months, 6 months")
    stipend_amount = models.CharField(max_length=100, blank=True, help_text="e.g., Rs. 10,000/month")
    application_deadline = models.DateField()
    application_link = models.URLField(blank=True)
    contact_email = models.EmailField()
    company_logo = models.ImageField(upload_to='company_logos/', blank=True, null=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.position} at {self.company_name}"
    
    @property
    def is_deadline_passed(self):
        from django.utils import timezone
        return self.application_deadline < timezone.now().date()

# Create your models here.
