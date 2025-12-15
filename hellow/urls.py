from django.urls import path
from . import views

urlpatterns = [
    path('blogsdata/', views.blog_list, name='data'),
]
