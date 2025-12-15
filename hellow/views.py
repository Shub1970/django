from django.http import JsonResponse
from django.shortcuts import render
from .models import *
# Create your views here.


def blog_list(request):
    blogs = Blog.objects.all()
    data = [{"id":str(blog.id),"title":blog.title} for blog in blogs]
    return JsonResponse(data, safe=False)
