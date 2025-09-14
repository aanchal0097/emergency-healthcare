from django.contrib import admin
from django.urls import path, include  # ✅ include import zaroori

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('accounts.urls')),
]
