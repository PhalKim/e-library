from django.conf import settings


def site(request):
    return {"library_name": settings.LIBRARY_NAME}
