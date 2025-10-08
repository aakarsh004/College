from .models import CollegeInfo

def college_info(request):
    college = CollegeInfo.objects.last()  # Always fetch the latest entry
    return {
        'college_info': college
    }

