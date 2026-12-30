from datetime import timedelta

from django.contrib.auth.models import AbstractUser, BaseUserManager
from django.db import models
from django.utils import timezone

class UserManager(BaseUserManager):
    use_in_migrations = True

    def create_user(self, email=None, phone=None, **extra):
        if not (email or phone):
            raise ValueError("An email or phone is required")
        user = self.model(
            email=self.normalize_email(email) if email else None, 
            phone=phone or None,
            **extra
        )
        user.set_unusable_password()
        user.save(using=self._db)
        return user

    def create_superuser(self, email, password, **extra):
        extra.setdefault('is_staff', True)
        extra.setdefault('is_superuser',True)
        user = self.model(email=self.normalize_email(email), **extra)
        user.set_password(password)
        user.save(using=self._db)
        return user

    
class User(AbstractUser):
    username = None
    email = models.EmailField(unique=True,null=True, blank=True)
    phone = models.CharField(max_length=15, blank=True, null=True)

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = []
    objects = UserManager()

    @property
    def is_driver(self):
        return hasattr(self, "driver_profile")

    def __str__(self):
        return self.email or self.phone or f"User #{self.pk}"

    @property
    def has_complete_profile(self):
        return bool(self.first_name.strip() and self.last_name.strip())

class LoginOTP(models.Model):
    identifier = models.CharField( max_length=254, db_index=True)
    code_hash = models.CharField(max_length=128)
    created_at = models.DateTimeField(auto_now_add=True)
    expires_at = models.DateTimeField()
    attempts = models.PositiveIntegerField(default=0)

    def is_expired(self):
            return timezone.now() > self.expires_at
    
    @classmethod
    def expiry_time(cls, minutes=10):
        return timezone.now() + timedelta(minutes=minutes)
    
