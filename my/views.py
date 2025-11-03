from django.shortcuts import render, redirect
from .models import Photo



def home(request):
    if request.method == "POST":
        Photo.objects.create(
            title=request.POST.get("title"),
            image=request.FILES.get("image")
        )
        return redirect("/")
    return render(request, "home.html", {"data": Photo.objects.all()})