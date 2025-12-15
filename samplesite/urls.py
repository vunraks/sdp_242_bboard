from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',include('bboard.urls', namespace='bboard')),
    path('test/', include('testapp.urls')),
]