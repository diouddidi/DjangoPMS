from django.db import models
from ships.models import Navire

class Conteneur(models.Model):
    TYPE_CHOICES = [
        ('DRY', 'Dry standard'),
        ('REEFER', 'Réfrigéré'),
        ('OPEN_TOP', 'Open top'),
        ('FLAT_RACK', 'Flat rack'),
        ('TANK', 'Citerne'),
        ('HIGH_CUBE', 'High cube'),
    ]
    TAILLE_CHOICES = [
        ('20', '20 pieds'),
        ('40', '40 pieds'),
        ('45', '45 pieds'),
    ]
    STATUT_CHOICES = [
        ('DISPONIBLE', 'Disponible'),
        ('EN_TRANSIT', 'En transit'),
        ('AU_PORT', 'Au port'),
        ('LIVRE', 'Livré'),
        ('EN_DOUANE', 'En douane'),
    ]

    numero = models.CharField(max_length=20, unique=True)
    type_conteneur = models.CharField(max_length=20, choices=TYPE_CHOICES, default='DRY')
    taille = models.CharField(max_length=5, choices=TAILLE_CHOICES, default='20')
    poids_max_kg = models.DecimalField(max_digits=10, decimal_places=2)
    poids_actuel_kg = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    proprietaire = models.CharField(max_length=200, blank=True)
    statut = models.CharField(max_length=20, choices=STATUT_CHOICES, default='DISPONIBLE')
    navire_actuel = models.ForeignKey(Navire, on_delete=models.SET_NULL, null=True, blank=True, related_name='conteneurs')
    description_cargaison = models.TextField(blank=True)
    matiere_dangereuse = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['numero']
        verbose_name = "Conteneur"

    def __str__(self):
        return f"Conteneur {self.numero} ({self.taille}ft {self.type_conteneur})"


class Transporteur(models.Model):
    TYPE_CHOICES = [
        ('CAMION', 'Camion'),
        ('TRAIN', 'Train'),
        ('BARGE', 'Barge fluviale'),
    ]
    STATUT_CHOICES = [
        ('DISPONIBLE', 'Disponible'),
        ('EN_MISSION', 'En mission'),
        ('MAINTENANCE', 'En maintenance'),
    ]

    nom = models.CharField(max_length=200)
    immatriculation = models.CharField(max_length=50, unique=True)
    type_transport = models.CharField(max_length=20, choices=TYPE_CHOICES)
    capacite_evp = models.IntegerField()
    chauffeur = models.CharField(max_length=200, blank=True)
    contact_tel = models.CharField(max_length=30, blank=True)
    statut = models.CharField(max_length=20, choices=STATUT_CHOICES, default='DISPONIBLE')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Transporteur terrestre"

    def __str__(self):
        return f"{self.nom} ({self.immatriculation})"
