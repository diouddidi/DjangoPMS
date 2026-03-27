from rest_framework import viewsets, filters
from rest_framework.decorators import action
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from .models import Compagnie, Navire
from .serializers import CompagnieSerializer, NavireSerializer, NavireDetailSerializer

class CompagnieViewSet(viewsets.ModelViewSet):
    queryset = Compagnie.objects.all()
    serializer_class = CompagnieSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]
    filterset_fields = ['pays_origine', 'actif']
    search_fields = ['nom', 'code']

class NavireViewSet(viewsets.ModelViewSet):
    queryset = Navire.objects.select_related('compagnie').all()
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['type_navire', 'statut', 'compagnie', 'pavillon']
    search_fields = ['nom', 'imo', 'mmsi']
    ordering_fields = ['nom', 'annee_construction']

    def get_serializer_class(self):
        if self.action == 'retrieve':
            return NavireDetailSerializer
        return NavireSerializer

    @action(detail=True, methods=['get'])
    def historique_escales(self, request, pk=None):
        navire = self.get_object()
        from operations.models import Escale
        from operations.serializers import EscaleSerializer
        escales = Escale.objects.filter(navire=navire).order_by('-date_arrivee_prevue')[:20]
        serializer = EscaleSerializer(escales, many=True)
        return Response(serializer.data)
