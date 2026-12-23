from django.contrib import admin
from .models import MyUser,Country,State,Address,City,Profile

# Register your models here.


class MyUser_admin(admin.ModelAdmin):
    list_display = ["user","is_seller","is_customer"]


admin.site.register(MyUser,MyUser_admin)

class profile_admin(admin.ModelAdmin):
    list_display = ["myuser","First_name","Last_name","Contact_num","Gender","address"]

admin.site.register(Profile,profile_admin)


class country_admin(admin.ModelAdmin):
    list_display = ["country_name","country_code","country_id"]


admin.site.register(Country,country_admin)


class State_admin(admin.ModelAdmin):
    list_display = ["state_name","state_id","country"]


admin.site.register(State,State_admin)


class city_admin(admin.ModelAdmin):
    list_display = ["city_name","city_id","state"]


admin.site.register(City,city_admin)


class adress_admin(admin.ModelAdmin):
    list_display = ["area_id","Area_name","street_name","House_no","Area_pin","city"]


admin.site.register(Address,adress_admin)