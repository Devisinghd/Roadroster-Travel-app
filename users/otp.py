import secrets
from datetime import timedelta

from django.contrib.auth.hashers import check_password, make_password
from django.core.mail import send_mail
from django.utils import timezone

from .models import LoginOTP

MAX_ATTEMPTS = 5
RESEND_AFTER = timedelta(seconds=60)

def send_otp(identifier):
    recent = LoginOTP.objects.filter(identifier=identifier, created_at__gt=timezone.now() - RESEND_AFTER).exists()
    if recent:
        return False

    code = f"{secrets.randbelow(10**6):06d}"
    LoginOTP.objects.filter(identifier=identifier).delete()
    LoginOTP.objects.create(identifier=identifier, code_hash=make_password(code), expires_at=timezone.now() + timedelta(minutes=10))

    if "@" in identifier:
        send_mail("Your login code",f" Your code is {code}. It expires in 10 minutes", None, [identifier])
    else:
        print(f"[DEV SMS to {identifier}] Code: {code}")

    return True


def check_otp(identifier, code):
    otp = LoginOTP.objects.filter(identifier=identifier).first()
    if otp is None or otp.expires_at < timezone.now() or otp.attempts >= MAX_ATTEMPTS:
        return False
    otp.attempts += 1
    otp.save(update_fields=['attempts'])
    if not check_password(code, otp.code_hash):
        return False
    otp.delete()
    return True