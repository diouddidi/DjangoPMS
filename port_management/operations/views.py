from rest_framework import viewsets, filters, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from django.utils import timezone
from .models import Escale, MouvementConteneur, Alerte
from .serializers import EscaleSerializer, MouvementConteneurSerializer, AlerteSerializer

class EscaleViewSet(viewsets.ModelViewSet):
    queryset = Escale.objects.select_related('navire', 'port', 'quai').all()
    serializer_class = EscaleSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['statut', 'port', 'navire']
    search_fields = ['numero_escale', 'navire__nom', 'port__nom']
    ordering_fields = ['date_arrivee_prevue', 'created_at']

    @action(detail=True, methods=['post'])
    def arrivee(self, request, pk=None):
        escale = self.get_object()
        escale.date_arrivee_reelle = timezone.now()
        escale.statut = 'EN_COURS'
        if escale.quai:
            escale.quai.statut = 'OCCUPE'
            escale.quai.save()
        escale.save()
        return Response({'message': f'Arrivée enregistrée pour {escale.numero_escale}', 'statut': escale.statut})

    @action(detail=True, methods=['post'])
    def depart(self, request, pk=None):
        escale = self.get_object()
        escale.date_depart_reelle = timezone.now()
        escale.statut = 'TERMINEE'
        if escale.quai:
            escale.quai.statut = 'DISPONIBLE'
            escale.quai.save()
        escale.save()
        return Response({'message': f'Départ enregistré pour {escale.numero_escale}', 'statut': escale.statut})

    @action(detail=True, methods=['get'])
    def mouvements(self, request, pk=None):
        escale = self.get_object()
        mouvements = escale.mouvements.all()
        serializer = MouvementConteneurSerializer(mouvements, many=True)
        return Response(serializer.data)

    @action(detail=True, methods=['get'])
    def alertes(self, request, pk=None):
        escale = self.get_object()
        alertes = escale.alertes.all()
        serializer = AlerteSerializer(alertes, many=True)
        return Response(serializer.data)

class MouvementConteneurViewSet(viewsets.ModelViewSet):
    queryset = MouvementConteneur.objects.select_related('conteneur', 'escale').all()
    serializer_class = MouvementConteneurSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]
    filterset_fields = ['type_mouvement', 'escale', 'transporteur']
    search_fields = ['conteneur__numero']

class AlerteViewSet(viewsets.ModelViewSet):
    queryset = Alerte.objects.all()
    serializer_class = AlerteSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]
    filterset_fields = ['niveau', 'type_alerte', 'resolue', 'port', 'navire']
    search_fields = ['titre', 'description']

    @action(detail=True, methods=['post'])
    def resoudre(self, request, pk=None):
        alerte = self.get_object()
        alerte.resolue = True
        alerte.date_resolution = timezone.now()
        alerte.save()
        return Response({'message': 'Alerte résolue', 'date_resolution': alerte.date_resolution})

    @action(detail=False, methods=['get'])
    def critiques(self, request):
        alertes = Alerte.objects.filter(niveau='CRITIQUE', resolue=False)
        serializer = AlerteSerializer(alertes, many=True)
        return Response(serializer.data)
