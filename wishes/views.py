from django.shortcuts import render, redirect, get_object_or_404
from .forms import WishCreationForm
from django.contrib.auth.decorators import login_required
from random import randint
from django.utils import timezone
from notifapp.views import *
from event.models import *

@login_required
def createWish(request):  
    if request.method == "POST":
        form = WishCreationForm(request.POST, request.FILES)
        if form.is_valid():
            wish = form.save(commit=False)  
            wish.user = request.user        
            wish.save()
            wish_created_notification(request.user, wish)
            return redirect('profile')
    else:
        form = WishCreationForm()
    
    return render(request, 'createWish.html', {'form': form, 'edit_mode' : False})

@login_required
def deleteWish(request, wish_id):
    wish = get_object_or_404(Wish, id=wish_id, user=request.user)
    wish_removed_notification(request.user, wish)
    wish.delete()
    return redirect('profile')

@login_required
def editWish(request, wish_id):
    wish = get_object_or_404(Wish, id=wish_id, user=request.user)

    if request.method == "POST":
        form = WishCreationForm(request.POST, request.FILES, instance=wish)
        if form.is_valid():
            form.save()
            wish_edited_notification(request.user, wish)
            return redirect('profile')
    else:
        form = WishCreationForm(instance=wish)

    context = {
        'form': form,
        'wish': wish,
        'edit_mode' : True,
    }

    return render(request=request, template_name='createWish.html', context=context)

@login_required
def profile(request):  
    wishes = Wish.objects.filter(user=request.user) 
    events = Event.objects.filter(master=request.user)
    
    context = {
        'user': request.user,
        'wishes': wishes, 
        'events':events,
    }
    
    return render(request, 'profile.html', context)


def allWishes(request):
    wishes = Wish.objects.filter(is_public=True)

    context = {
        'wishes': wishes,

    }

    return render(request=request, template_name='allWishesPage.html', context=context)

def wishesByCategory(request, category):
    allWishes = Wish.objects.filter(category=category, is_public=True)
    privateWishes = Wish.objects.filter(category=category, is_public=False)

    context = {
        'public_wishes' : allWishes,
        'private_wishes' : privateWishes,
        'category' : category,
        'sess_user' : request.user
    }

    return render(request, 'wishesByCategoryPage.html', context=context)

def searchUser(request):
    allUsers = User.objects.all()
    query = request.GET.get('q', '')
    users = allUsers  

    if query:
        users = User.objects.filter(username__icontains=query)

    context = {
        'users': users,
        'query': query,
    }

    return render(request, 'searchUserPage.html', context)

def showUser(request, username):
    user = get_object_or_404(User, username=username)
    
    is_following = False
    if request.user.is_authenticated and request.user != user:
        is_following = request.user.following.filter(id=user.id).exists()
    
    wishes = Wish.objects.filter(user=user, is_public=True) if not is_following else Wish.objects.filter(user=user)

    context = {
        'profile_user': user,
        'wishes': wishes,
        'is_following': is_following,
    }
    
    return render(request, 'publicProfile.html', context)

@login_required
def followUser(request, username):
    user_to_follow = get_object_or_404(User, username=username)

    if user_to_follow != request.user:
        request.user.following.add(user_to_follow)
        new_follower_notification(request.user, user_to_follow)

    return redirect('showUser', username=username)

@login_required
def unfollowUser(request, username):
    user_to_unfollow = get_object_or_404(User, username=username)

    if user_to_unfollow != request.user:
        request.user.following.remove(user_to_unfollow)
        unfollow_notification(request.user, user_to_unfollow)

    return redirect('showUser', username=username)

def linkTg(request, username):
    profile_user = get_object_or_404(User, username=username)

    code = randint(0,10000000)
    print(f"LOG : VIEWS : linkTg : GEN : code = {code}")
    time_now = timezone.now()
    print(f"LOG : VIEWS : linkTg : GEN : time = {time_now}")

    profile_user.tg_temp_code = code
    profile_user.tg_created_at = time_now
    profile_user.save() 

    context = {
        'profile_user': profile_user,
    }

    print(f"LOG : VIEWS : lingTg : SET : code = {profile_user.tg_temp_code}")
    print(f"LOG : VIEWS : lingTg : SET : time = {profile_user.tg_created_at}")
    return render(request, 'tgLinkPage.html', context)