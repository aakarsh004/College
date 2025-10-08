from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('add-notice/', views.add_notice, name='add_notice'),
    path('chatbot/', views.chatbot_response, name='chatbot_response'),
]