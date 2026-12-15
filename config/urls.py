from django.conf import settings
from django.contrib import admin
from django.urls import include, path

from apps.core.views import healthz

admin.site.site_header = f"{settings.LIBRARY_NAME} administration"
admin.site.site_title = settings.LIBRARY_NAME

urlpatterns = [
    path("", include("apps.dashboard.urls")),
    path("accounts/", include("apps.accounts.urls")),
    path("admin/", admin.site.urls),
    path("healthz/", healthz, name="healthz"),
]

handler400 = "apps.core.views.bad_request"
handler403 = "apps.core.views.permission_denied"
handler404 = "apps.core.views.page_not_found"
handler500 = "apps.core.views.server_error"
