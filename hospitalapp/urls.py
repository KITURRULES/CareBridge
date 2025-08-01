
from django.contrib import admin
from django.urls import path
from hospitalapp import views
urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.index, name='index'),
    path('service-details/', views.service,name='service-details'),
    path('starter-page/',views.starter,name='starter-page'),
]
