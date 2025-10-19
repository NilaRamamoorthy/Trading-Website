# trade/context_processors.py

from .models import Logo

def logo_processor(request):
    logo = Logo.objects.first()
    return {'logo': logo}
