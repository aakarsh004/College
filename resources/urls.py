from django.urls import path
from . import views

urlpatterns = [
    path('', views.resources, name='resources'),  # Step 1: Choose Course
    path('<slug:course_slug>/', views.parts, name='parts'),  # Step 2: Choose Semester
    path('<slug:course_slug>/<str:part>/', views.subjects, name='subjects'),  # Step 3: Choose Subject
    path('<slug:course_slug>/<str:part>/<int:subject_id>/', views.resources_detail, name='resources_detail'),  # Step 4: View Resources
]