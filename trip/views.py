from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
# Create your views here.

@login_required
def dashboard(request):
    if request.user.has_complete_profile:
        redirect('complete_profile')
    return render(request,'trip/dashboard.html')