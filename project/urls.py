from django.contrib import admin
from django.urls import path,include


urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('main_app.urls')),
    path("auth/", include("django.contrib.auth.urls")),

    path('ckeditor5/', include('django_ckeditor_5.urls')),
]
