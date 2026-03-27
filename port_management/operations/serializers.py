from rest_framework import serializers
from .models import Escale, MouvementConteneur, Alerte

class EscaleSerializer(serializers.ModelSerializer):
    navire_nom = serializers.CharField(source='navire.nom', read_only=True)
    port_nom = serializers.CharField(source='port.nom', read_only=True)
    quai_numero = serializers.CharField(source='quai.numero', read_only=True)
    duree_heures = serializers.SerializerMethodField()

    class Meta:
        model = Escale
        fields = '__all__'

    def get_duree_heures(self, obj):
        if obj.date_arrivee_reelle and obj.date_depart_reelle:
            delta = obj.date_depart_reelle - obj.date_arrivee_reelle
            return round(delta.total_seconds() / 3600, 1)
        return None

class MouvementConteneurSerializer(serializers.ModelSerializer):
    conteneur_numero = serializers.CharField(source='conteneur.numero', read_only=True)
    class Meta:
        model = MouvementConteneur
        fields = '__all__'

class AlerteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Alerte
        fields = '__all__'
