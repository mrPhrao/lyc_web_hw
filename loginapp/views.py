from django.shortcuts import render, redirect, get_object_or_404
from .forms import *
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from .models import User
from notifapp.views import data_edited_notification

# Create your views here.

def loginSuccess(request):
    return render(request, 'loginSuccessPage.html')

def Register(request):
    if request.method == "POST":
        form = CustomUserForm(request.POST, request.FILES)
        if form.is_valid():
            user = form.save()
            login(request=request, user=user)

            return redirect('profile')
    else:
        form = CustomUserForm()
    
    return render(request=request, template_name='registerPage.html', context={'form':form, 'edit_mode':False})


def home(request):
    return render(request, 'homePage.html')

@login_required
def editProfile(request):
    user = get_object_or_404(User, username=request.user.username)

    if request.method == "POST":
        form = UserEditForm(request.POST, request.FILES, instance=user)
        if form.is_valid():
            form.save()
            data_edited_notification(user)
            return redirect('profile')
    else:
        form = UserEditForm(instance=user)

    context = {
        'form': form,
        'user': user,
        'edit_mode': True,
    }

    return render(request, 'registerPage.html', context)

@login_required
def logout(requset):
    user = get_object_or_404(User, username = requset.user.username )