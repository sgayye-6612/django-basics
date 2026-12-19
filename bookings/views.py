from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import filters, viewsets
from .models import Service
from .serializers import ServiceSerializer


class ServiceViewSet(viewsets.ModelViewSet):
    queryset = Service.objects.select_related("business").all().order_by("id")
    serializer_class = ServiceSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ["business"]
    search_fields = ["name"]
    ordering_fields = ["price", "duration_minutes"]