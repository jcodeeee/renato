from django.urls import path
from . import views

urlpatterns = [
    path('student_list/', views.student_list, name="Student List"),
    path('student_profile/', views.student_profile, name="Student Profile"),
    path('fbv/', views.hello_world, name="FUNCTION BASED"),
    path('cbv/', views.HelloWorldView.as_view(), name="CLASS BASED"),

]