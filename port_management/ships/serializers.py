from rest_framework import serializers
from .models import Compagnie, Navire

class CompagnieSerializer(serializers.ModelSerializer):
    nombre_navires = serializers.SerializerMethodField()
    class Meta:
        model = Compagnie
        fields = '__all__'
    def get_nombre_navires(self, obj):
        return obj.navires.count()

class NavireSerializer(serializers.ModelSerializer):
    compagnie_nom = serializers.CharField(source='compagnie.nom', read_only=True)
    class Meta:
        model = Navire
        fields = '__all__'

class NavireDetailSerializer(NavireSerializer):
    compagnie = CompagnieSerializer(read_only=True)
    class Meta(NavireSerializer.Meta):
        fields = '__all__'
