from rest_framework import serializers
from .models import Conteneur, Transporteur

class ConteneurSerializer(serializers.ModelSerializer):
    navire_nom = serializers.CharField(source='navire_actuel.nom', read_only=True)
    taux_remplissage = serializers.SerializerMethodField()
    class Meta:
        model = Conteneur
        fields = '__all__'
    def get_taux_remplissage(self, obj):
        if obj.poids_max_kg > 0:
            return round(float(obj.poids_actuel_kg) / float(obj.poids_max_kg) * 100, 1)
        return 0

class TransporteurSerializer(serializers.ModelSerializer):
    class Meta:
        model = Transporteur
        fields = '__all__'
