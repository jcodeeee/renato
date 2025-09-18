from django.shortcuts import render
from django.http import HttpResponse

from .models import Member
from django.template import loader

def members(request):
    mymembers = Member.objects.all().values()
    template = loader.get_template('template.html')
    context = {
        'mymembers': mymembers 
    }
    return HttpResponse(template.render(context, request))

# Create your views here.

def testing(request):
    template = loader.get_template('template.html')
    context = {
        'firstname': 'Linus',
        'greeting': 1,
    }
    return HttpResponse(template.render(context, request))