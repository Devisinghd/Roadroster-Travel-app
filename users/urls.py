from django.urls import path
from . import views

urlpatterns = [
    path('identify',views.identify,name='identify'),
    path('verify_otp', views.verify_otp,name='verify_otp'),
    path("verify/resend/", views.resend_otp, name="resend_otp"),
    path('logout',views.logout_view, name='logout'),
]

