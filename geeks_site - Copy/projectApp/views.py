from django.shortcuts import render
from django.http import HttpResponse
from .models import GeeksModel

from rest_framework import viewsets
from .models import Book
from .serializers import BookSerializer

from django.shortcuts import redirect
from django.contrib.auth import login
from django.contrib.auth.models import User
from .models import UserProfile
import google.oauth2.credentials
import googleapiclient.discovery
from django.conf import settings
import requests

def google_callback(request):
    code = request.GET.get("code")

    # Exchange code for tokens
    token_url = "https://oauth2.googleapis.com/token"
    data = {
        "code": code,
        "client_id": settings.GOOGLE_CLIENT_ID,
        "client_secret": settings.GOOGLE_CLIENT_SECRET,
        "redirect_uri": "http://localhost:8001/google/callback/",
        "grant_type": "authorization_code",
    }

    response = requests.post(token_url, data=data)
    tokens = response.json()

    access_token = tokens.get("access_token")

    # Fetch user profile (email)
    userinfo_url = "https://www.googleapis.com/oauth2/v2/userinfo"
    user_info = requests.get(
        userinfo_url, headers={"Authorization": f"Bearer {access_token}"}
    ).json()

    email = user_info["email"]
    name = user_info.get("name", "User")
    google_id = user_info.get("id")
    google_picture = user_info.get("picture")
    refresh_token = tokens.get("refresh_token")

    # Create or get user in Django auth system
    user, created = User.objects.get_or_create(username=email, defaults={
        "email": email,
        "first_name": name
    })

    # Create or update profile
    profile, _ = UserProfile.objects.get_or_create(user=user)
    profile.google_id = google_id
    profile.picture_url = google_picture
    profile.access_token = access_token
    profile.refresh_token = refresh_token
    profile.save()

    # Login user using Django session
    login(request, user)

    # Save to session for template use
    request.session["google_email"] = email
    request.session["google_name"] = name
    request.session["google_picture"] = google_picture

    return redirect("signin_success")


def home(request):
    return render(request, "home.html")

def dashboard(request):
    profile = request.user.userprofile
    return render(request, "dashboard.html", {
        "name": request.user.first_name,
        "pic": profile.picture_url
    })


def signin_success(request):
    context = {
        "email": request.session.get("google_email"),
        "name": request.session.get("google_name"),
        "picture": request.session.get("google_picture"),
    }
    return render(request, "signin_success.html", context)



class BookViewSet(viewsets.ModelViewSet):
    queryset = Book.objects.all()
    serializer_class = BookSerializer



from django.shortcuts import redirect
from django.conf import settings

def google_login(request):
    google_auth_url = (
        "https://accounts.google.com/o/oauth2/v2/auth"
        "?client_id=" + settings.GOOGLE_CLIENT_ID +
        "&redirect_uri=http://localhost:8001/google/callback/"
        "&response_type=code"
        "&scope=https://www.googleapis.com/auth/userinfo.email https://www.googleapis.com/auth/userinfo.profile"
        "&access_type=offline"
        "&prompt=consent"
    )
    return redirect(google_auth_url)



