from django.shortcuts import render
from .forms import MachineForm, RateForm
from django.contrib.auth.decorators import login_required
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