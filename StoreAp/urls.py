
from django.contrib import admin
from django.urls import path
from StoreAp import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('index/', views.index, name='index'),
    path('gallery/', views.gallery, name='gallery'),
    path('services/', views.services,  name='services'),
]

