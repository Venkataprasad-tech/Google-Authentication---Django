# Google Sign-in Authentication (Django)

Simple Django project that demonstrates Google OAuth2 Sign-in and stores user info in the Django database.

## Features
- Google Sign-in (OAuth 2.0)
- Create or get Django `User` on successful login
- Redirect to a success page showing Google Name, Email and Profile Picture
- Secure handling of credentials (instructions included)

## Repo structure
google-signin-auth/
├── .gitignore
├── README.md
├── credentials.json # local only — DO NOT COMMIT
├── manage.py
├── requirements.txt
├── geeks_site/ # django project
└── projectapp/ # django app with auth views


IMP:-

Set env vars in .env or your system:
GOOGLE_CLIENT_ID=your_client_id
GOOGLE_CLIENT_SECRET=your_client_secret
