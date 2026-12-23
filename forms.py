from django.contrib.auth.forms import forms
from django.contrib.auth.models import User
from .models import MyUser,Address,State,City,Country,Profile


class User_form(forms.ModelForm):
    class Meta:
        model = User
        fields = ("username", "email", "password")


class Profile_form(forms.ModelForm):
    Area_name = forms.CharField(max_length=20)
    street_name = forms.CharField(max_length=20)
    House_no = forms.IntegerField()
    Area_pin = forms.IntegerField()
    country = forms.ModelChoiceField(Country.objects.all())
    state = forms.ModelChoiceField(State.objects.all())
    city = forms.ModelChoiceField(City.objects.all())


    class Meta:
        model = Profile
        exclude = ("myuser","address","is_active","profile_completion")


class My_user_form(forms.ModelForm):
    class Meta:
        model = MyUser
        exclude = ("user",)