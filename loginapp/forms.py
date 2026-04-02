from django.contrib.auth.forms import UserCreationForm
from django import forms
from .models import User

class CustomUserForm(UserCreationForm):
    email = forms.EmailField(max_length=100, label='Email', required=True)
    first_name = forms.CharField(max_length=100, label='First name', required=True)
    second_name = forms.CharField(max_length=100, label='Second name', required=False)

    class Meta:
        model = User
        fields = [
            'username',
            'first_name',
            'last_name',
            'email',
            'age',
            'gender',
            'phone',
            'profilePic',
            'password1',
            'password2',
        ]
        widgets = {
            'profilePic': forms.ClearableFileInput(attrs={'accept': 'image/*'}),
        }

    def clean_age(self):
        age = self.cleaned_data.get('age')
        if age:
            if age <= 0 or age > 99:
                raise forms.ValidationError('Age must be between 1 and 100')
            
        return age
    
    def clean_phone(self):
            phone = self.cleaned_data.get('phone')
            if phone:
                digits = ''.join(filter(str.isdigit, phone))
                if len(digits) < 10:
                    raise forms.ValidationError('Phone must have at least 10 digits')
            return phone
    
    def clean_profilePic(self):
        pfp = self.cleaned_data.get('profilePic')

        if pfp:

            allowed = ['pdf', 'jpg', 'jpeg', 'jfif', 'png']
            extension = pfp.name.split('.')[-1]

            if not extension in allowed:
                raise forms.ValidationError(f"Picture extension : {extension} is not allowed")
            
            if not pfp.size <= 10 * 1024 * 1024:
                raise forms.ValidationError('Picture is too large')
            
        return pfp

    def clean_gender(self):
        gender = self.cleaned_data.get('gender')

        if gender:
            if gender == "None":
                raise forms.ValidationError('Gender must be selected')

        return gender
    

class UserEditForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ['first_name', 'last_name', 'email', 'age', 'gender', 'phone', 'profilePic']
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)