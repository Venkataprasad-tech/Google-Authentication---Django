from django.contrib import admin
from django.urls import path, include
from projectApp import views

urlpatterns = [
    path('', views.home, name='home'),
    path('admin/', admin.site.urls),
    path('', include('projectApp.urls')),
     path('google/callback/', views.google_callback, name='google_callback'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('signin-success/', views.signin_success, name='signin_success'),
]
