from django.urls import path
from . import views

urlpatterns = [
    path('students/', views.student_list, name='student_list'),
    path('courses/', views.course_list, name='course_list'),
    path('enrollments/', views.enrollment_list, name='enrollment_list'),
    path('professors/', views.professor_list, name='professor_list'),
    path('payments/', views.payment_list, name='payment_list'),
]