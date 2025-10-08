from django.db import models

class Course(models.Model):
    name = models.CharField(max_length=100, unique=True)  # "BCA", "BBA", "Mass Communication"
    slug = models.SlugField(unique=True, help_text="URL-friendly name, e.g., 'bca'")

    def __str__(self):
        return self.name

class Subject(models.Model):
    name = models.CharField(max_length=100)
    code = models.CharField(max_length=20, unique=True)
    semester = models.IntegerField(help_text="e.g., 1 for First Year Part 1")
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='subjects', null=True, blank=True)  # 👈 ADD null=True, blank=True
    def __str__(self):
        return f"{self.name} ({self.code}) - {self.course.name}"

class Resource(models.Model):
    RESOURCE_TYPES = [
        ('notes', 'Study Notes'),
        ('pyqs', 'Previous Year Questions'),
        ('sample_papers', 'Sample Papers'),
        ('syllabus', 'Syllabus'),
        ('assignments', 'Assignments'),
    ]
    
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    resource_type = models.CharField(max_length=20, choices=RESOURCE_TYPES)
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE, related_name='resources')
    file = models.FileField(upload_to='uploads/resources/')
    uploaded_by = models.CharField(max_length=100, default="Admin")
    uploaded_at = models.DateTimeField(auto_now_add=True)
    download_count = models.IntegerField(default=0)
    
    class Meta:
        ordering = ['-uploaded_at']
    
    def __str__(self):
        return f"{self.title} - {self.get_resource_type_display()}"