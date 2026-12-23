from django.urls import path
from . import views

urlpatterns = [
    path("regc/", views.registerview_customer, name="reg_cust"),
    path("regs/", views.registerview_seller, name="reg_selller"),
    path("sellreg/", views.seller_reg, name="seller_reg"),
    path("custreg/", views.customer_reg, name="customer_reg"),
    path("sin/", views.signinView, name="sinin"),
    path("lout/", views.logout_view, name="logout"),
    path("cnfrm/", views.confirmation, name="otp_cnfrm"),
    path("ldstts/", views.load_states, name="load_st"),
    path("ldcitys/", views.load_city, name="load_ct"),
    path("act/<uidb64>/<token>", views.activate, name="activate")
]