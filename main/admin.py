from django.contrib import admin
from .models import CollegeInfo, Notice

@admin.register(CollegeInfo)
class CollegeInfoAdmin(admin.ModelAdmin):
    list_display = ('name', 'phone', 'email', 'website')

@admin.register(Notice)
class NoticeAdmin(admin.ModelAdmin):
    list_display = ('title', 'is_important', 'created_by', 'created_at', 'is_active')
    list_filter = ('is_important', 'is_active', 'created_at')
    search_fields = ('title', 'content')
