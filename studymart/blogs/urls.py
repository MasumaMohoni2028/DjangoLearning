from django.urls import path
from . import views

urlpatterns = [
    path('b/', views.blogs1, name='blogs1'),
    path('t/', views.teachers_info)
]
