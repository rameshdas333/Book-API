
from django.contrib import admin
from django.urls import include, path
from library import views
import library

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/v1/', include('library.urls')),

]
