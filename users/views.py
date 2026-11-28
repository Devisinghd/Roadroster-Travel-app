from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import login, get_user_model, logout as auth_logout
from .form import IdentifierForm, OTPForm, ProfileForm
from .otp import check_otp, send_otp
from django.views.decorators.http import require_POST
from django.contrib.auth.decorators import login_required
# Create your views here.

User = get_user_model()

def identify(request):
    form = IdentifierForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        identifier = form.cleaned_data["identifier"]
        if not send_otp(identifier):
            messages.error(request, "Please wait a minute before requesting another code.")
            return render(request, 'users/identify.html', {'form':form})
        request.session["otp_identifier"] = identifier
        return redirect('verify_otp')
    return render(request, 'users/identify.html', {'form':form})


def verify_otp(request):
    identifier = request.session.get("otp_identifier")
    if not identifier:
        return redirect('identify')

    form = OTPForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        if check_otp(identifier, form.cleaned_data["code"]):
            field = "email" if "@" in identifier else "phone"
            user = User.objects.filter(**{field:identifier}).first()
            if user is None:
                user = User.objects.create_user(**{field: identifier})

            del request.session["otp_identifier"]
            login(request, user, backend="django.contrib.auth.backends.ModelBackend")
            if not request.user.has_complete_profile:
                return redirect('complete_profile')
            return redirect('dashboard')
        form.add_error("code", "Invalid or expired code.")
    return render(request, 'users/verify_otp.html', {'form': form, 'identifier':identifier})

def resend_otp(request):
    identifier = request.session.get("otp_identifier")
    if not identifier:
        return redirect('identify')

    if not send_otp(identifier):
        messages.error(request, "Please wait a minute before requesting another code.")
    else:
        messages.success(request, "A new code has been sent to your identifier.")
    return redirect('verify_otp')

def logout_view(request):
    if request.method == 'POST':
        auth_logout(request)
    return render(request, 'users/logout.html')

@login_required
def complete_profile(request):
    if request.user.has_complete_profile:
        return redirect('dashboard')

    form = ProfileForm(request.POST or None, instance=request.user)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('dashboard')
    return render(request, 'users/complete_profile.html', {'form':form})

def profile(request):
    return render(request, 'users/profile.html')