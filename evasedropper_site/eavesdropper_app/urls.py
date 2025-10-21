# eavesdropper_app/urls.py

from django.urls import path
from . import views

urlpatterns = [
    # 🚨 CRITICAL: This URL pattern must be named 'home' 🚨
    path('', views.home, name='home'), 
    path('', views.home, name='info'),
    # This is the path for the quiz itself
    path('quiz/', views.safety_quiz, name='safety_quiz'),
    path('protect/', views.safety_quiz, name='protect'),
    path('viz/', views.visualizations, name='viz'),
]