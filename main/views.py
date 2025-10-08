from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages
from django.http import JsonResponse
from .models import Notice, CollegeInfo
from .forms import NoticeForm

def is_staff_user(user):
    return user.is_staff or user.is_superuser

def home(request):
    notices = Notice.objects.filter(is_active=True)[:5]
    college_info = CollegeInfo.objects.first()
    
    context = {
        'notices': notices,
        'college_info': college_info,
    }
    return render(request, 'home.html', context)

@login_required
@user_passes_test(is_staff_user)
def add_notice(request):
    if request.method == 'POST':
        form = NoticeForm(request.POST)
        if form.is_valid():
            notice = form.save(commit=False)
            notice.created_by = request.user
            notice.save()
            messages.success(request, 'Notice posted successfully!')
            return redirect('home')
    else:
        form = NoticeForm()
    
    return render(request, 'admin/add_notice.html', {'form': form})

def chatbot_response(request):
    if request.method == 'POST':
        import json
        data = json.loads(request.body)
        user_message = data.get('message', '').lower()
        
        # Simple chatbot logic
        if 'notes' in user_message:
            response = "📚 You can find study notes in the Resources section. What subject are you looking for?"
        elif 'pyq' in user_message or 'previous year' in user_message:
            response = "📝 Previous Year Questions are available in Resources. Which semester's PYQs do you need?"
        elif 'sample paper' in user_message:
            response = "📄 Sample papers are organized by subject in the Resources section. Check it out!"
        elif 'course' in user_message:
            response = "🎓 Visit our Courses section to see all available programs, fees, and admission details."
        elif 'internship' in user_message:
            response = "💼 Check the Internships section for latest opportunities and application deadlines."
        elif 'hello' in user_message or 'hi' in user_message:
            response = "👋 Hello! I'm here to help you with notes, PYQs, sample papers, courses, and internships. What do you need?"
        else:
            response = "🤖 I can help you find study materials, course information, and internship opportunities. Please ask about notes, PYQs, sample papers, courses, or internships."
        
        return JsonResponse({'response': response})
    
    return JsonResponse({'error': 'Invalid request'})

# Create your views here.
