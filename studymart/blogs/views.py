from django.shortcuts import render
from django.http import HttpResponse
from blogs.models import Teacher
# Create your views here.

def blogs1(request):
    return render(request,'blogs/blogs.html')


def teachers_info(request):
    teach= Teacher.objects.all()
    return render(request,'blogs/t.html', {'thr':teach} )