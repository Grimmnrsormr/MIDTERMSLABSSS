from django.urls import path, include
from django.contrib import admin

urlpatterns = [
    path('admin/', admin.site.urls),
    path('items/', include('app.urls')),  # Include app.urls at /items/
    path('', include('app.urls')),  # Include app.urls at the root
]