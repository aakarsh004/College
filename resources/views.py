from django.shortcuts import render, get_object_or_404
from .models import Course, Subject, Resource

# ---------------------------------------------
# STEP 1: COURSE SELECTION
# Renders: resources.html
# URL: /resources/
# ---------------------------------------------
def resources(request):
    courses = Course.objects.all()
    return render(request, "resources/resources.html", {"courses": courses})


# ---------------------------------------------
# STEP 2: SEMESTER (PART) SELECTION
# Renders: parts.html
# URL: /resources/<slug:course_slug>/
# ---------------------------------------------
def parts(request, course_slug):
    course = get_object_or_404(Course, slug=course_slug)
    # Get all semesters available for this course
    semesters = Subject.objects.filter(course=course).values_list('semester', flat=True).distinct().order_by('semester')
    # Convert to ["Semester 1", "Semester 2", ...] for display
    parts = [f"Semester {sem}" for sem in semesters]
    return render(request, "resources/parts.html", {
        "course": course,
        "parts": parts,
        "course_slug": course_slug  # Pass slug for URL building
    })


# ---------------------------------------------
# STEP 3: SUBJECT SELECTION
# Renders: subjects.html
# URL: /resources/<slug:course_slug>/<str:part>/
# ---------------------------------------------
def subjects(request, course_slug, part):
    course = get_object_or_404(Course, slug=course_slug)
    # Extract semester number from "Semester 1" → 1
    try:
        semester_number = int(part.replace("Semester ", ""))
    except ValueError:
        semester_number = 1  # fallback

    subjects = Subject.objects.filter(course=course, semester=semester_number)
    return render(request, "resources/subjects.html", {
        "course": course,
        "part": part,
        "subjects": subjects,
        "course_slug": course_slug
    })


# ---------------------------------------------
# STEP 4: RESOURCE DETAIL (Notes, PYQs, Sample Papers)
# Renders: resources_detail.html
# URL: /resources/<slug:course_slug>/<str:part>/<int:subject_id>/
# ---------------------------------------------
def resources_detail(request, course_slug, part, subject_id):
    course = get_object_or_404(Course, slug=course_slug)
    subject = get_object_or_404(Subject, id=subject_id, course=course)

    # Fetch resources by type
    notes = subject.resources.filter(resource_type='notes')
    pyqs = subject.resources.filter(resource_type='pyqs')
    sample_papers = subject.resources.filter(resource_type='sample_papers')
    syllabus = subject.resources.filter(resource_type='syllabus')
    assignments = subject.resources.filter(resource_type='assignments')

    context = {
        "course": course,
        "part": part,
        "subject": subject,
        "notes": notes,
        "pyqs": pyqs,
        "sample_papers": sample_papers,
        "syllabus": syllabus,
        "assignments": assignments,
    }
    return render(request, "resources/resources_detail.html", context)