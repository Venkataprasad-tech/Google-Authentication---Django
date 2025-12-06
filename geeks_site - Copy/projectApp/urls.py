from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views 
from .views import BookViewSet

router = DefaultRouter()
router.register(r'books', BookViewSet)

urlpatterns = [
    path("google/login/", views.google_login, name="google_login"),
    path("google/callback/", views.google_callback, name="google_callback"),
    path("dashboard/", views.dashboard, name="dashboard"),
    path("signin-success/", views.signin_success, name="signin_success"),

]
