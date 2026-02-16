"""
URL configuration for project17 project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from app.views import *
urlpatterns = [
    path('admin/', admin.site.urls),
    path("insert_topic/",insert_topic),
    path("insert_webpage/",insert_webpage),
    path("insert_accessRecord/",insert_accessRecord),
    path("display_Topic/",display_Topic),
    path("display_webpage/",display_webpage),
    path("updated_webpage/",updated_webpage,name="updated_webpage"),
    path("deleted_webpage/",deleted_webpage,name="deleted_webpage"),
    path("Topic_Insert/",Topic_Insert,name="Topic_Insert")

]
