from django.contrib import admin
from django.urls import path
from django.urls import include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('api.urls')), #api/ で始まるものは、すべて api アプリの urls.py に任せる。
]
