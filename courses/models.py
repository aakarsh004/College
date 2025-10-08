from django.db import models

class Course(models.Model):
    COURSE_TYPES = [
        ('undergraduate', 'Undergraduate'),
        ('postgraduate', 'Postgraduate'),
        ('diploma', 'Diploma'),
        ('certificate', 'Certificate'),
    ]
    
    name = models.CharField(max_length=200)
    code = models.CharField(max_length=20, unique=True)
    course_type = models.CharField(max_length=20, choices=COURSE_TYPES)
    duration = models.CharField(max_length=50, help_text="e.g., 4 years, 2 years")
    description = models.TextField()
    eligibility = models.TextField(help_text="Eligibility criteria")
    fees = models.DecimalField(max_digits=10, decimal_places=2, help_text="Annual fees")
    seats_available = models.IntegerField(default=0)
    image = models.ImageField(upload_to='course_images/', blank=True, null=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['name']
    
    def __str__(self):
        return f"{self.name} ({self.code})"

# Create your models here.
