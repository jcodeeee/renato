from django.shortcuts import render
from .models import Student

# Create your views here.
from django.http import HttpResponse

def student_list(request):
    students = Student.objects.all()
    return render(request, 'Student.html', {'students': students})

def course_list(request):
    return HttpResponse("Course List")

def enrollment_list(request):
    return HttpResponse("Enrollment List")

def professor_list(request):
    return HttpResponse("Professor List")

def payment_list(request):
    return HttpResponse("Payment List")

