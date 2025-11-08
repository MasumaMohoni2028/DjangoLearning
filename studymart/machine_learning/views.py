from django.http import HttpResponse
from django.shortcuts import render

# Create your views here.
def machine_learning(request):
    Teachers={'names':['Shakil', 'Mejbah', 'Shohanur']}
    return render(request,'machine_learning/machine_learning.html',context=Teachers)


def Decision_tree(request):
    return render(request,'machine_learning/DT.html')

def KNN(request):
    return render(request,'machine_learning/knn.html')

def random_forest(request):
    return render(request,'machine_learning/random_forest.html')

