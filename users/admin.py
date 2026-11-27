from django.contrib import admin
from .models import User, LoginOTP, DriverProfile
# Register your models here.

admin.site.register(User)
admin.site.register(LoginOTP)

@admin.register(DriverProfile)
class DriverProfileAdmin(admin.ModelAdmin):
    list_display = ("user", "home_city", "vehicle_model", "vehicle_number", "is_verified")
    list_filter = ("is_verified", "vehicle_category", "home_city")
    search_fields = ("user__email", "vehicle_number", "licence_number")
