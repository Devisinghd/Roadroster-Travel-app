from django.shortcuts import render
from .forms import MachineForm, RateForm, FarmerForm
from django.contrib.auth.decorators import login_required
from .models import Farmer
# Create your views here.

@login_required
def addmachine(request):
    if request.method == 'POST':
        form = MachineForm(request.POST or None)
        if form.is_valid():
            machine = form.save(commit=False)
            machine.owner = request.user
            machine.save()
    else:
        form = MachineForm()
    return render(request, 'work/add_machine.html', {'form': form})

@login_required
def addrate(request):
    if request.method == 'POST':
        form = RateForm(request.POST or None)
        if form.is_valid():
            rate = form.save(commit=False)
            rate.owner = request.user
            rate.save()
    else:
        form = RateForm()
    return render(request, 'work/add_rate.html', {'form': form})

@login_required
def addfarmer(request):
    if request.method == 'POST':
        form = FarmerForm(request.POST or None)
        if form.is_valid():
            farmer = form.save(commit=False)
            farmer.owner = request.user
            farmer.save()
    else:
        form = FarmerForm()
    return render(request, 'work/add_farmer.html', {'form': form})

def dashboard(request):
    farmers = Farmer.objects.all()
    return render(request, 'work/dashboard.html', {'farmers':farmers})