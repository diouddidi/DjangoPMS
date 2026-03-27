from rest_framework import viewsets, filters
from rest_framework.decorators import action
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from .models import Port, Quai
from .serializers import PortSerializer, PortDetailSerializer, QuaiSerializer

class PortViewSet(viewsets.ModelViewSet):
    queryset = Port.objects.all()
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['pays', 'actif']
    search_fields = ['nom', 'code_port', 'ville']
    ordering_fields = ['nom', 'created_at']

    def get_serializer_class(self):
        if self.action == 'retrieve':
            return PortDetailSerializer
        return PortSerializer

    @action(detail=True, methods=['get'])
    def quais(self, request, pk=None):
        port = self.get_object()
        quais = port.quais.all()
        serializer = QuaiSerializer(quais, many=True)
        return Response(serializer.data)

    @action(detail=True, methods=['get'])
    def statistiques(self, request, pk=None):
        port = self.get_object()
        from operations.models import Escale
        escales_actives = Escale.objects.filter(port=port, statut='EN_COURS').count()
        escales_total = Escale.objects.filter(port=port).count()
        return Response({
            'port': port.nom,
            'total_quais': port.quais.count(),
            'quais_disponibles': port.quais.filter(statut='DISPONIBLE').count(),
            'quais_occupes': port.quais.filter(statut='OCCUPE').count(),
            'escales_actives': escales_actives,
            'escales_total': escales_total,
        })

class QuaiViewSet(viewsets.ModelViewSet):
    queryset = Quai.objects.select_related('port').all()
    serializer_class = QuaiSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]
    filterset_fields = ['port', 'type_quai', 'statut']
    search_fields = ['nom', 'numero']
