
from django.urls import path
from . import views
urlpatterns = [   
    path('machine_learning/',views.machine_learning),
    path('random_forest/',views.random_forest),
    path('Decision_tree/',views.Decision_tree),
    path('KNN/',views.KNN),
    #path('dl/',views.deep),
]
