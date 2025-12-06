# TODO: Pass Google Data From View → Template

- [ ] Modify google_callback view in projectApp/views.py to save google_email, google_name, google_picture to session after login.
- [ ] Update signin_success view in projectApp/views.py to retrieve Google data from session and pass to template context.
- [ ] Update templates/signin_success.html to display google_name, google_email, and google_picture from context.
