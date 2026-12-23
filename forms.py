from django.contrib.auth.forms import forms
from.models import Products


class product_form(forms.ModelForm):
    class Meta:
        model = Products
        exclude = ("user_info",)