from django.shortcuts import render,redirect,get_object_or_404
from .models import ShortURL

def home(r):
    if r.method=='POST':
        s=ShortURL.objects.create(original_url=r.POST['url'])
        return render(r,'shortener/home.html',{'short_url':s})
    return render(r,'shortener/home.html')