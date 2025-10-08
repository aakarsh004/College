from django.contrib import admin
from .models import Course, Subject, Resource

@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug']
    prepopulated_fields = {'slug': ('name',)}

@admin.register(Subject)
class SubjectAdmin(admin.ModelAdmin):
    list_display = ['name', 'code', 'semester', 'course']
    list_filter = ['course', 'semester']
    search_fields = ['name', 'code']

@admin.register(Resource)
class ResourceAdmin(admin.ModelAdmin):
    list_display = ['title', 'resource_type', 'subject', 'uploaded_by', 'download_count']
    list_filter = ['resource_type', 'subject__course', 'subject']
    search_fields = ['title', 'description', 'subject__name']
    readonly_fields = ['download_count', 'uploaded_at']