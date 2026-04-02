from django import forms
from django.utils import timezone

from .models import Event
from .models import EventDate

class EventCreationForm(forms.ModelForm):
    class Meta:
        model = Event 
        fields = [
            'title',
            'comment',
            'pic',
            'max_people'
        ]
        widgets = {
            'comment' : forms.Textarea(attrs={'rows' : 4}),
            'pic' : forms.ClearableFileInput(attrs={'accept' : 'image/*'}),
        }
    
    def clean_max_people(self):
        max_people = self.cleaned_data.get('max_people')
        if max_people and max_people <= 1:
            raise forms.ValidationError("Number must be bigger than 1")
        return max_people
    
    def clean_pic(self):
        pic = self.cleaned_data.get('pic')

        if pic:

            allowed = ['pdf', 'jpg', 'jpeg', 'jfif', 'png']
            extension = pic.name.split('.')[-1]

            if not extension in allowed:
                raise forms.ValidationError(f"Picture extension : {extension} is not allowed")
            
            if not pic.size <= 10 * 1024 * 1024:
                raise forms.ValidationError('Picture is too large')
            
        return pic

class EventDateForm(forms.ModelForm):
    class Meta:
        model = EventDate
        fields = ['date']
        widgets = {
            'date' : forms.DateTimeInput(attrs={'type' : 'datetime-local'})
        }

    def clean_date(self):
        date = self.cleaned_data.get('date')
        if date and date <= timezone.now():
            raise forms.ValidationError("Please don't plan your past!")
        return date  