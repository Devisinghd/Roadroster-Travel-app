from django.db import models
from django.conf import settings
from datetime import date
import uuid
from django.db.models import F, Q, Sum
# Create your models here.

class Machine(models.Model):
    class Kind(models.TextChoices):
        TRACTOR = "tractor", "ट्रैक्टर"
        HARVESTER = "harvester", "हार्वेस्टर"
        SEED_DRILL = "seed_drill", "सीड ड्रिल"
        OTHER = "other", "अन्य"

    owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name='machines')

    machine_kind = models.CharField(max_length=50, choices=Kind.choices)
    reg_number = models.CharField(max_length=50, blank=True)
    is_active = models.BooleanField(default=True)


    def __str__(self):
        return self.machine_kind

class Rate(models.Model):

    owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name='rate')

    machine_kind = models.CharField(max_length=20, choices=Machine.Kind.choices)
    work_name = models.CharField(max_length=60)
    rate_per_hour = models.DecimalField(max_digits=8, decimal_places=2)
    valid_form = models.DateField(default=date.today)
    is_active = models.BooleanField(default=True)


    def __str__(self):
        return f"{self.work_name} ₹{self.rate_per_hour}/घंटा"

class Farmer(models.Model):

    owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name='farmer')

    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=16, blank=True)
    village = models.CharField(max_length=100, blank=True)
    notes = models.CharField(max_length=200, blank=True)
    pulic_token = models.UUIDField(default=uuid.uuid4, unique=True, editable=False)

    def balance(self):
        charged = self.jobs.filter(status=Jobs.Status.FINISHED).aggregate(s=Sum('amount'))['s'] or None
        paid = self.payments.aggregate(s=Sum('amount'))['s'] or None
        return charged - paid

    def __str__(self):
        return f"{self.name} {self.village}" if self.village else self.name

