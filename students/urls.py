from django.urls import path
from . import views

urlpatterns = [
    path('students/', views.students_list, name='students_list'),
    path('students/<int:id>/', views.student_detail, name='student_detail'),
]
