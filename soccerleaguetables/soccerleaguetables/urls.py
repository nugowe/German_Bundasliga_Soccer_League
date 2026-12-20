from django.contrib import admin
from django.urls import path, include

try:
    from .api import api
except ModuleNotFoundError:
    api = None

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('core.urls')),
]

if api is not None:
    urlpatterns.append(path("api/", api.urls))
