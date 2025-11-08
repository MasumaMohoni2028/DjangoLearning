
from django.urls import path
from . import views
urlpatterns = [   
    path('deepi/',views.deepi),
    path('reg/',views.registration),
    
]