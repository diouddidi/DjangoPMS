from rest_framework import serializers
from .models import Port, Quai

class QuaiSerializer(serializers.ModelSerializer):
    port_nom = serializers.CharField(source='port.nom', read_only=True)
    class Meta:
        model = Quai
        fields = '__all__'

class PortSerializer(serializers.ModelSerializer):
    nombre_quais = serializers.SerializerMethodField()
    quais_disponibles = serializers.SerializerMethodField()

    class Meta:
        model = Port
        fields = '__all__'

    def get_nombre_quais(self, obj):
        return obj.quais.count()

    def get_quais_disponibles(self, obj):
        return obj.quais.filter(statut='DISPONIBLE').count()

class PortDetailSerializer(PortSerializer):
    quais = QuaiSerializer(many=True, read_only=True)
    class Meta(PortSerializer.Meta):
        fields = '__all__'
