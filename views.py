from django.core.mail import EmailMessage
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.sites.shortcuts import get_current_site
from django.http import HttpResponse
from django.shortcuts import redirect, render
from django.template.loader import render_to_string
from django.utils.encoding import force_bytes, force_text
from django.utils.http import urlsafe_base64_encode, urlsafe_base64_decode
from .forms import User_form,My_user_form,Profile_form
from .models import Address, City, Country, State, MyUser
from .tokens import account_activation_token
from django.views.decorators.csrf import csrf_protect
from django.contrib.auth.models import User
from faker import Faker
from django.core.mail import send_mail
from pr1.settings import EMAIL_HOST_USER

fake = Faker()
otp = fake.random_number(digits = 6)


def customer_reg(request):
    form = User_form()
    # form1 = My_user_form()
    if request.method == "POST":
        # form1 = My_user_form(request.POST)
        form = User_form(request.POST)
        if form.is_valid():
            #and form1.is_valid():
            user = form.save(commit=False)
            pw = user.password
            user.set_password(pw)
            user.is_active = False
            user.save()
            myuser = MyUser.objects.create(user=user, is_customer=True)
            myuser.save()
            current_site = get_current_site(request)
            mail_subject = 'Register to your Shopify Project account.'
            message = render_to_string('acc_active_email.html', {
                'user': user,
                'domain': current_site.domain,
                'uid': urlsafe_base64_encode(force_bytes(user.pk)),
                'token': account_activation_token.make_token(user),
            })
            to_email = form.cleaned_data.get('email')
            email = EmailMessage(mail_subject, message, to=[to_email])
            email.send()
            return render(request, "emailsent.html", {})
            # reg_form = form1.save(commit=False)
            # reg_form.is_customer = True
            # reg_form.save()
            # return redirect("sinin")
        else:
            messages.error(request,"Invalid Credentials!*")
    template_name = "userform.html"
    context = {"form": form}
    return render(request, template_name, context)


def seller_reg(request):
    form = User_form()
    # form1 = My_user_form()
    if request.method == "POST":
        # form1 = My_user_form(request.POST)
        form = User_form(request.POST)
        if form.is_valid():
            # and form1.is_valid():
            user = form.save(commit=False)
            pw = user.password
            user.set_password(pw)
            user.is_active = False
            user.save()
            myuser = MyUser.objects.create(user=user, is_seller=True)
            myuser.save()
            current_site = get_current_site(request)
            mail_subject = 'Activate your blog account.'
            message = render_to_string('acc_active_email.html', {
                'user': user,
                'domain': current_site.domain,
                'uid':urlsafe_base64_encode(force_bytes(user.pk)),
                'token': account_activation_token.make_token(user),
            })
            to_email = form.cleaned_data.get('email')
            email = EmailMessage(mail_subject, message, to=[to_email])
            email.send()
            return render(request,"emailsent.html",{})
        else:
            messages.error(request, "Invalid Credentials!*")
    template_name = "userform.html"
    context = {"form": form}
    return render(request, template_name, context)


def activate(request, uidb64, token):
    try:
        uid = force_text(urlsafe_base64_decode(uidb64))
        user = User.objects.get(pk=uid)
    except(TypeError, ValueError, OverflowError, User.DoesNotExist):
        user = None
    if user is not None and account_activation_token.check_token(user, token):
        user.is_active = True
        user.save()
        login(request, user)
        return redirect('sinin')
        # return HttpResponse('Thank you for your email confirmation. Now you can login your account.')
    else:
        return HttpResponse('Activation link is invalid!')
        # return messages.error(request,"Activation link is invalid!")


def registerview_customer(request):
    form1 = Profile_form()
    if request.method == "POST":
        form1 = Profile_form(request.POST)
        if form1.is_valid():
            # mail = form.cleaned_data.get("email")
            reg_form = form1.save(commit=False)
            reg_form.profile_completion = True
            reg_form.myuser = MyUser.objects.get(user=request.user)
            city = City.objects.get(city_name= form1.cleaned_data.get("city"))
            ad = Address.objects.create(Area_name=form1.cleaned_data.get("Area_name"),
                                        street_name=form1.cleaned_data.get("street_name"),
                                        House_no=form1.cleaned_data.get("House_no"),
                                        Area_pin=form1.cleaned_data.get("Area_pin"),
                                        city=city)
            reg_form.address = ad
            reg_form.save()
            return redirect("customer_show")
        else:
            messages.error(request,"Invalid Credentials!*")
    template_name = "profile_comletion_cust.html"
    context = {"form": form1}
    return render(request, template_name, context)


def registerview_seller(request):
    form1 = Profile_form()
    if request.method == "POST":
        form1 = Profile_form(request.POST)
        if form1.is_valid():
            # mail = form.cleaned_data.get("email")
            reg_form = form1.save(commit=False)
            reg_form.profile_completion = True
            reg_form.myuser = MyUser.objects.get(user=request.user)
            city = City.objects.get(city_name= form1.cleaned_data.get("city"))
            ad = Address.objects.create(Area_name = form1.cleaned_data.get("Area_name"),
                                        street_name = form1.cleaned_data.get("street_name"),
                                        House_no = form1.cleaned_data.get("House_no"),
                                        Area_pin = form1.cleaned_data.get("Area_pin"),
                                        city = city)
            reg_form.address = ad
            reg_form.save()
            # send_mail("OTP sent", str(otp), EMAIL_HOST_USER, [mail])
            return redirect("prdct")
        else:
            messages.error(request,"Invalid Credentials!*")
    template_name = "profile_completeion_sellr.html"
    context = {"form": form1}
    return render(request, template_name, context)


def confirmation(request):
    if request.method == "POST":
        otp_1 = request.POST.get("otprr")
        if int(otp_1) == otp:
            # ob.save()
            return redirect("sinin")
        else:
            template_name = "otp_verification.html"
            context = {"text": "Otp verification Failed, Enter again!"}
            return render(request, template_name, context)
    template_name = "verification.html"
    context = {"text": "Enter otp to verify "}
    return render(request, template_name, context)


def signinView(request):
    if request.method == "POST":
        u = request.POST.get("username1")
        p = request.POST.get("password1")
        user = authenticate(username=u, password=p)
        if user is not None:
            myuser = MyUser.objects.get(user = user)
            if myuser.is_seller:
                login(request, user)
                return redirect("home2")
            else:
                login(request, user)
                return redirect("home")
        else:
            messages.error(request, "Invalid Credintionals*")
    template_name = 'sinin.html'
    context = {}
    return render(request, template_name, context)


def logout_view(request):
    logout(request)
    return redirect('sinin')


def load_states(request):
    country_id = request.GET.get("country")
    states = State.objects.filter(country_id=country_id).order_by("state_name")
    return render(request,"dropdownstate.html",{"states":states})


def load_city(request):
    state_id = request.GET.get("state")
    cities = City.objects.filter(state_id=state_id).order_by("city_name")
    return render(request, "dropdowncities.html", {"cities": cities})


