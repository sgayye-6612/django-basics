from django.shortcuts import render

# Create your views here.
from django.http import JsonResponse
from .models import Service


def service_list(request):
    services = Service.objects.select_related("business").all()
    data = [
        {
            "id": s.id,
            "name": s.name,
            "business": s.business.name,
            "price": str(s.price),
        }
        for s in services
    ]
    return JsonResponse(data, safe=False)