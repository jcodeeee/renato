from django.shortcuts import render
from django.http import HttpResponse
from django.views import View

#THIS IS A  FUNCTION-BASED VIEWS

def hello_world(request):
    return HttpResponse("HELLO FROM FUNCTION-BASED!")

#THIS IS A CLASS-BASED VIEWS

class HelloWorldView(View):
    def get(self, request):
        return HttpResponse("HELLO FROM CLASS-BASED!")
    
def student_profile(request):
    student = [
        {"name":"Renato Dela Cruz", "age":26, "course":"BSIT"},
        {"name":"Justine Dela Cruz", "age":31, "course":"BSIT"},
        {"name":"Mark Angelo Dela Cruz", "age":11, "course":"BSIT"}
    ]
    return render(request, "student_profile.html", {"student":student})

def student_list(request):
    students = [
        {"name": "Mark", "age":35},
        {"name": "Renato", "age":35},
        {"name": "DESO", "age":35}
    ]
    return render(request, "student_list.html", {"students":students})
