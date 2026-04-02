from django import forms
from .models import Wish

class WishCreationForm(forms.ModelForm):
    class Meta:
        model = Wish
        fields = [
            'title',
            'comment',
            'price',
            'pic',
            'url',
            'is_public',
            'category',
        ]
        widgets = {
            'pic': forms.ClearableFileInput(attrs={'accept': 'image/*'}),
            'comment': forms.Textarea(attrs={'rows': 4}),
            'category' : forms.Select(attrs={'class' : 'category-select'})
        }
    
    def clean_pic(self):  
        pic = self.cleaned_data.get('pic')
        
        if pic:
            allowed = ['jpg', 'jpeg', 'jfif', 'png', 'gif', 'webp'] 
            extension = pic.name.split('.')[-1].lower()
            
            if extension not in allowed:
                raise forms.ValidationError(f"Extension '{extension}' is not allowed")
            
            if pic.size > 10 * 1024 * 1024:  
                raise forms.ValidationError('Image is too large (max 10MB)')
        
        return pic
    
    def clean_price(self):
        price = self.cleaned_data.get('price')

        if price:
            currency = price[-1]
            
            if currency.isdigit():
                raise forms.ValidationError('Please write currency ($)')

            if currency != '$':
                raise forms.ValidationError(f"currency : {currency} is not allowed, only $")
            
        return price