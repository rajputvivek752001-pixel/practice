from django.contrib import admin
from django.urls import path, include
from . import views

urlpatterns = [
    
    path('courses/', views.CourseListCreateView.as_view(), name='courses'),
    path('enroll/', views.EnrollView.as_view(), name='enroll'),
    path('students/<int:id>/enrollments/', views.StudentEnrollmentsView.as_view(), name='student-enrollments'),
]
