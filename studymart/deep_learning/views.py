from django.shortcuts import render
from django.contrib.auth.forms import UserCreationForm

def deepi(request):
    return render(request, 'deep_learning/deep_learning.html')

def registration(request):
    if request.method == "POST":
        fm = UserCreationForm(request.POST)
        if fm.is_valid():
            fm.save()
            # success message / redirect ইচ্ছেমতো
    else:
        fm = UserCreationForm()
    return render(request, 'deep_learning/register.html', {'form': fm})  # ✅ form, not from
