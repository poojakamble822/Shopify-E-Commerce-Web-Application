from django.contrib.auth.models import User
from django.db import models
from django.contrib.auth.validators import validators
from django.dispatch import receiver

# Create your models here.
from django.db.models.signals import post_save


class Country(models.Model):
    country_name = models.CharField(max_length=20)
    country_code = models.IntegerField()
    country_id = models.AutoField(primary_key=True)

    def __str__(self):
        return self.country_name


class State(models.Model):
    country = models.ForeignKey(Country,on_delete=models.CASCADE)
    state_name = models.CharField(max_length=20)
    state_id = models.AutoField(primary_key=True)

    def __str__(self):
        return self.state_name


class City(models.Model):
        state = models.ForeignKey(State,on_delete=models.CASCADE)
        city_name = models.CharField(max_length=20)
        city_id = models.AutoField(primary_key=True)

        def __str__(self):
            return self.city_name


class Address(models.Model):
    area_id = models.AutoField(primary_key=True)
    Area_name = models.CharField(max_length=40)
    street_name = models.CharField(max_length=40)
    House_no = models.IntegerField()
    Area_pin = models.IntegerField()
    city = models.ForeignKey(City, on_delete=models.CASCADE)

    def __str__(self):
        return self.Area_name


gen = [('Male', 'Male'), ('Female', 'Female')]


class MyUser(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE,null=True, related_name="my_user")
    is_seller = models.BooleanField(default=False)
    is_customer = models.BooleanField(default=False)

    def __str__(self):
        return self.user.username


class Profile(models.Model):
    myuser = models.OneToOneField(MyUser, on_delete=models.CASCADE, null=True, related_name="profile")
    First_name = models.CharField(max_length=20, null=True)
    Last_name = models.CharField(max_length=20, null=True)
    Contact_num = models.BigIntegerField(unique=True, validators=[validators.MaxValueValidator(9999999999),
                                                                  validators.MinValueValidator(1111111111)])
    Gender = models.CharField(choices=gen, max_length=20)
    address = models.ForeignKey(Address, on_delete=models.CASCADE, related_name="address", null=True, blank=True)
    profile_completion = models.BooleanField(default=False)

    def __str__(self):
        return self.myuser.user.username
