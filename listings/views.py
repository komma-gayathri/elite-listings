from django.shortcuts import render,redirect
from .models import PropertyListing
from django.http import HttpResponse
def home(request):
    properties=PropertyListing.objects.all().order_by('-listed_date')
    return render(request,"home.html",{'properties':properties})
# Create your views here.
def add(request):
    return render(request,"add.html")

def addtask(request):
    title=request.POST.get("title")
    description=request.POST.get("description")
    price=request.POST.get("price")
    location=request.POST.get("location")
    bedrooms=request.POST.get("bedrooms")
    bathrooms=request.POST.get("bathrooms")
    area=request.POST.get("area")
    image=request.FILES.get("image")

    property=PropertyListing(
        title=title,
        description=description,
        price=price,
        location=location,
        bedrooms=bedrooms,
        bathrooms=bathrooms,
        area=area,
        image=image
    )
    property.save()
    return redirect("/")

def edit(request,property_id):
    property=PropertyListing.objects.get(id=property_id)

    return render(request,"edit.html",{'property':property})


def edittask(request,property_id):
    property=PropertyListing.objects.get(id=property_id)

    property.title=request.POST.get("title")
    property.description=request.POST.get("description")
    property.price=request.POST.get("price")
    property.location=request.POST.get("location")
    property.bedrooms=request.POST.get("bedrooms")
    property.bathrooms=request.POST.get("bathrooms")
    property.area=request.POST.get("area")
    if request.FILES.get("image")!=None:
        property.image=request.FILES.get("image")

    property.save()
    return redirect("/")    

def delete(request,property_id):
    property=PropertyListing.objects.get(id=property_id)
    property.delete()
    return redirect("/")