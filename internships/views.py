from django.shortcuts import render
from django.utils import timezone
from .models import Internship

def internships_view(request):
    internships = Internship.objects.filter(
        is_active=True,
        application_deadline__gte=timezone.now().date()
    )
    
    # Filter by internship type
    internship_type = request.GET.get('type')
    if internship_type:
        internships = internships.filter(internship_type=internship_type)
    
    context = {
        'internships': internships,
        'internship_types': Internship.INTERNSHIP_TYPES,
        'selected_type': internship_type,
    }
    return render(request, 'internships/internships.html', context)

# Create your views here.
