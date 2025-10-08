from django.shortcuts import render
from .models import Course

def courses_view(request):
    courses = Course.objects.filter(is_active=True)
    
    # Filter by course type
    course_type = request.GET.get('type')
    if course_type:
        courses = courses.filter(course_type=course_type)
    
    context = {
        'courses': courses,
        'course_types': Course.COURSE_TYPES,
        'selected_type': course_type,
    }
    return render(request, 'courses/courses.html', context)

# Create your views here.
