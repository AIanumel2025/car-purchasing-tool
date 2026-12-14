from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/", include("purchase.urls")),
    path("api/", include("running.urls")),
    path("api/", include("sorn.urls")),
]
