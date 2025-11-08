from django.shortcuts import render
from django.http import HttpResponse
from django.views import View           # ✅ সঠিক ইমপোর্ট
from .forms import TeacherRegistration  # ✅ স্পেস নেই

def data_analysis(request):             # ✅ snake_case নামকরণ ভাল
    return render(request, 'data_analysis/data_analysis.html')

def showformsdata(request):
    fm = TeacherRegistration()
    return render(request, 'data_analysis/forms.html', {'form': fm})

class DataAnalysis(View):               # ✅ View থেকে ইনহেরিট
    def get(self, request):
        return render(request, 'data_analysis/class.html')
