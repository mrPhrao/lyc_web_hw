"""
URL configuration for mysite project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

from django.contrib import admin
from django.urls import path

from loginapp import views as login_views
from wishes import views as wish_views
from event import views as event_views
from django.contrib.auth import views as auth_views

from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    #basic
    path('admin/', admin.site.urls),
    path('', login_views.home, name='home'),

    #login and register
    path('login/', auth_views.LoginView.as_view(template_name='loginPage.html'), name='login'),
    path('loginSuccess/', login_views.loginSuccess, name='loginSuccess'),
    path('register/', login_views.Register, name='register'),
    path('logout/', auth_views.LogoutView.as_view(next_page='home'), name='logout'),

    #profiles
    path('accounts/profile/', wish_views.profile, name= 'profile'),
    path('search/', wish_views.searchUser, name='searchUser'),
    path('user/<str:username>/', wish_views.showUser, name='showUser'),
    path('editProfile/', login_views.editProfile, name='editProfile'),

    #follows
    path('follow/<str:username>/', wish_views.followUser, name='followUser'),
    path('unfollow/<str:username>/', wish_views.unfollowUser, name='unfollowUser'),

    #Telegram
    path('linkTg/<str:username>/', wish_views.linkTg, name='linkTg'),
    
    #wishes
    path('allwishes/', wish_views.allWishes, name='allWishes'),
    path('createWish/', wish_views.createWish, name='createWish'),
    path('delete/<int:wish_id>/', wish_views.deleteWish, name='deleteWish'),
    path('edit/<int:wish_id>/', wish_views.editWish, name='editWish'),
    path('allWishes/<str:category>/', wish_views.wishesByCategory, name='wishesByCategory'),

    #events 
    path('allEvents/', event_views.AllEvents, name='allEvents'),
    path('addDate/<int:event_id>/', event_views.addDate, name='addDate'),
    path('attendTo/<int:event_id>/', event_views.attendToEvent, name='attendToEvent'),

    path('createEvent/', event_views.createEvent, name='createEvent'),
    path('editEvent/<int:event_id>/', event_views.editEvent, name='editEvent'),
    path('deleteEvent/<int:event_id>/', event_views.deleteEvent, name='deleteEvent'),
        


]+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
