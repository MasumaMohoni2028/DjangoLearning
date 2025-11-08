
from django.urls import path
from . import views
urlpatterns = [   
    path('dataAnalysis/',views.data_analysis, name='data'),
    path('f/', views.showformsdata),
    path('class/', views.DataAnalysis.as_view()),
    
]