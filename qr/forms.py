from django import forms


class qrcodeform(forms.Form):
    restaurant_name=forms.CharField(max_length=40)
    url=forms.CharField(max_length=100,label='url')
    
    