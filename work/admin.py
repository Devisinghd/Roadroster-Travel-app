from django.contrib import admin
from .models import Machine, Rate, Farmer 
# Register your models here.

admin.site.register(Machine)
admin.site.register(Rate)
admin.site.register(Farmer)