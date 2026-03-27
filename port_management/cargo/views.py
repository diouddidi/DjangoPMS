from rest_framework import viewsets, filters, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from .models import Conteneur, Transporteur
from .serializers import ConteneurSerializer, TransporteurSerializer

class ConteneurViewSet(viewsets.ModelViewSet):
    queryset = Conteneur.objects.all()
    serializer_class = ConteneurSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]
    filterset_fields = ['type_conteneur', 'taille', 'statut', 'navire_actuel', 'matiere_dangereuse']
    search_fields = ['numero', 'proprietaire', 'description_cargaison']

    @action(detail=True, methods=['get'])
    def historique(self, request, pk=None):
        conteneur = self.get_object()
        from operations.models import MouvementConteneur
        from operations.serializers import MouvementConteneurSerializer
        mouvements = MouvementConteneur.objects.filter(conteneur=conteneur).order_by('-date_mouvement')
        serializer = MouvementConteneurSerializer(mouvements, many=True)
        return Response(serializer.data)

class TransporteurViewSet(viewsets.ModelViewSet):
    queryset = Transporteur.objects.all()
    serializer_class = TransporteurSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]
    filterset_fields = ['type_transport', 'statut']
    search_fields = ['nom', 'immatriculation', 'chauffeur']
