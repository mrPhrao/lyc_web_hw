from django.shortcuts import render, redirect, get_object_or_404
from .models import Event, EventDate
from notifapp.views import *
from django.contrib.auth.decorators import login_required
from .forms import *


def AllEvents(request):
    events = Event.objects.all()

    context = {
        'events' : events,
    }

    return render(request, 'allEventsPage.html', context=context)

@login_required
def attendToEvent(request, event_id):
    user = request.user
    if not user.tg_chat_id:
        return redirect(request, 'pleaseLinkTgPage.html')
    event = get_object_or_404(Event, id=event_id)
    master = event.master

    if request.user in event.participants.all():
        return render(request, 'errorPage.html', {'message': 'You are already participating'})
    
    if request.user in event.pending.all():
        return render(request, 'errorPage.html', {'message': 'You already have a pending request'})
    
    if event.cur_people >= event.max_people:
        return render(request, 'errorPage.html', {'message': 'Event is full'})
    
    event.pending.add(user)

    attend_notification(user, master, event)

    context = {
        'event' : event,
        'master' : master,
        'sess_user' : user,
    }

    return render(request, 'attendToEventPage.html', context)

@login_required
def createEvent(request):
    if not request.user.tg_chat_id:
        return render(request, 'pleaseLinkTgPage.html')
    if request.method == "POST":
        form = EventCreationForm(request.POST, request.FILES)
        if form.is_valid():
            event = form.save(commit=False)
            event.master = request.user
            event.save()
            return redirect('addDate', event_id = event.id)
    else:
        form = EventCreationForm()

    return render(request, 'createEventPage.html', {'form': form})

@login_required
def addDate(request, event_id):
    event = Event.objects.get(id=event_id, master=request.user)

    if request.method == "POST":
        form = EventDateForm(request.POST)
        if form.is_valid():
            date = form.save(commit=False)
            date.event = event
            date.save()
            return redirect('addDate', event_id= event.id)
    else:
        form = EventDateForm()

    dates = event.dates.all()
    context = {
        'form':form,
        'event':event,
        'dates':dates
    }

    return render(request, 'addDatePage.html', context=context)

@login_required
def finishEvent(request, event_id):
    event = Event.objects.get(id= event_id, master= request.user)

    if event.dates.count() == 0:
        return redirect('addDate', event_id= event.id)
    
    return redirect('profile')

@login_required
def editEvent(request, event_id):
    event = get_object_or_404(Event, id=event_id, master=request.user)

    if request.method == "POST":
        form = EventCreationForm(request.POST, request.FILES, instance=event)
        if form.is_valid():
            form.save()
            event_edited_notification(event=event, master=request.user)
            return redirect('profile')
    else:
        form = EventCreationForm(instance=event)

    context = {
        'edit_mode' : True,
        'form' : form,
        'event' : event,
    }

    return render(request, 'createEventPage.html', context)

@login_required
def deleteEvent(request, event_id):
    event = get_object_or_404(Event, id=event_id, master=request.user)

    if request.method == "POST":
        reason = request.POST.get('reason', 'completed')

        if reason == 'completed':
            flag = Notification.Type.RMV_EVENT_SCS
        else:
            flag = Notification.Type.RMV_EVENT_CCL

        event_deleted_notification(event=event, flag=flag)

        event.delete()
        return redirect('profile')
    
    else:
        return redirect('profile')