from django.contrib import admin
from django.urls import path, include  # Make sure 'include' is imported

urlpatterns = [
    path('admin/', admin.site.urls),
    # Add this line to include all URLs from the 'academics' app.
    path('', include('academics.urls')),
]
