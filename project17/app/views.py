from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.

from app.models import *
def insert_topic(request):
    topic_name=input("Enter the Topic Name : ")
    LTO=Topic.objects.get_or_create(Topic_Name=topic_name)
    if LTO[1]:
        LTO=Topic.objects.all()
        d={"LTO":LTO}
        return render(request,"display_Topic.html",d)
    else:
        return HttpResponse("Topic name is already created")
    
def insert_webpage(request):
    topic_name=input("Enter the Topic Name: ")
    Topic_name=Topic.objects.get(Topic_Name=topic_name)
    name=input("Enter the Name : ")
    url=input("Enter the url : ")
    LWO=Webpage.objects.get_or_create(Topic_Name=Topic_name,Name=name,Url=url)
    if LWO[1]:
        LWO=Webpage.objects.all()
        d={"LWO":LWO}
        return render(request,"display_webpage.html",d)
    else:
        return HttpResponse("Already Exists")
def insert_accessRecord(request):
    name=input("Enter the Name : ")
    NAME=Webpage.objects.get(Name=name)
    author=input("Enter the author name: ")
    date=input("Enter the date(YYYY-MM-DD)")
    LAO=AccessRecord.objects.get_or_create(Name=NAME,Author=author,Date=date)
    if LAO[1]:
        LAO=AccessRecord.objects.all()
        d={"LAO":LAO}
        return render(request,"",d)
    else:
        return HttpResponse("Already Exist")
        
def display_Topic(request):
    LTO=Topic.objects.all()
    d={"LTO":LTO}
    return render(request,"display_Topic.html",d)

def display_webpage(request):
    LWO=Webpage.objects.all()
    d={"LWO":LWO}
    return render(request,"display_webpage.html",d)

def updated_webpage(request):
    #Updating query
    #--------------> update()method <-----------------#
    
    Webpage.objects.filter(Name="Virat").update(Url="https://virat.com")
    Webpage.objects.filter(Topic_Name="Cricket").update(Url="https://cricket.com")
    Webpage.objects.filter(Name="Balu").update(Topic_Name="Cricket")
    #Webpage.objects.filter(Name="Kumar").update(Topic_Name="Basketball")# IntegrityError : FOREIGN KEY constraint failed

    #---------------> update_or_create()method <--------------#
    Webpage.objects.update_or_create(Name="Virat",defaults={"Url":"https://viratkohli.com"})
    # Webpage.objects.update_or_create(Topic_Name="Cricket",defaults={"Url":"https://www.cricket.com"})#multiple rows can't updated
    #Webpage.objects.update_or_create(Name="Raina",defaults={"Topic_name":"Cricket"})#error
    CTO=Topic.objects.get(Topic_Name="Cricket")
    Webpage.objects.update_or_create(Name="Raina", defaults={"Topic_Name":CTO})   

    #After updating Fetching the data
    LWO=Webpage.objects.all()
    d={"LWO":LWO}
    return render(request,"display_webpage.html",d)


def deleted_webpage(request):
    #deleted query
    Webpage.objects.filter(Name="Balu").delete()
    
    #after deleted query fetching the data
    LWO=Webpage.objects.all()
    d={"LWO":LWO}
    return render(request,"display_webpage.html",d)

def Topic_Insert(request):
    return render(request,"insertform.html")




