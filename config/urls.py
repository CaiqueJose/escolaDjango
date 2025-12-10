from django.contrib import admin
from django.urls import path
from app.view import *

urlspatterns = [
    path('admin/', admin.site.urls),
    
]