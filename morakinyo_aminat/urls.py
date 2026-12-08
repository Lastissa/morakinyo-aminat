from django.conf import urls
from django.contrib import admin
from django.urls import path

from WEB_UI.urls import *

urlpatterns = [
    path('_admin/', admin.site.urls),
    path('', Home.as_view(), name='home'),
]
