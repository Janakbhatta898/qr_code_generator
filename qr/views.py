from django.shortcuts import render
import qrcode
from django.conf import settings
import os


from .forms import qrcodeform

def generate_qr_code(request):
    if request.method=='POST':
        form=qrcodeform(request.POST)
        if form.is_valid():
            name=form.cleaned_data['restaurant_name']
            url=form.cleaned_data['url']
            
            #using python package to generate qr png format
            filename=name+'menu.png'
            img=qrcode.make(url)
            file_path=os.path.join(settings.MEDIA_ROOT,filename)
            img.save(file_path)
            #image_url to show in frontend
            img_url=os.path.join(settings.MEDIA_URL,filename)
            return render(request,'image.html',{'namey':name,'image_url':img_url,'file_name':filename})
    else:
         form=qrcodeform()
    
    
         return render(request,'qr_code.html', {'form':form} )
        
        
   