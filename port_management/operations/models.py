from django.db import models
from ports.models import Port, Quai
from ships.models import Navire
from cargo.models import Conteneur, Transporteur

class Escale(models.Model):
    STATUT_CHOICES = [
        ('PLANIFIEE', 'Planifiée'),
        ('EN_COURS', 'En cours'),
        ('TERMINEE', 'Terminée'),
        ('ANNULEE', 'Annulée'),
        ('RETARDEE', 'Retardée'),
    ]

    navire = models.ForeignKey(Navire, on_delete=models.PROTECT, related_name='escales')
    port = models.ForeignKey(Port, on_delete=models.PROTECT, related_name='escales')
    quai = models.ForeignKey(Quai, on_delete=models.SET_NULL, null=True, blank=True, related_name='escales')
    numero_escale = models.CharField(max_length=30, unique=True)
    date_arrivee_prevue = models.DateTimeField()
    date_arrivee_reelle = models.DateTimeField(null=True, blank=True)
    date_depart_prevue = models.DateTimeField()
    date_depart_reelle = models.DateTimeField(null=True, blank=True)
    statut = models.CharField(max_length=20, choices=STATUT_CHOICES, default='PLANIFIEE')
    motif = models.CharField(max_length=200, blank=True, help_text="Chargement, déchargement, avitaillement, etc.")
    evp_charge = models.IntegerField(default=0)
    evp_decharge = models.IntegerField(default=0)
    observations = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-date_arrivee_prevue']
        verbose_name = "Escale"

    def __str__(self):
        return f"Escale {self.numero_escale} - {self.navire.nom} @ {self.port.nom}"


class MouvementConteneur(models.Model):
    TYPE_CHOICES = [
        ('CHARGEMENT', 'Chargement sur navire'),
        ('DECHARGEMENT', 'Déchargement du navire'),
        ('TRANSFER', 'Transfert de quai'),
        ('ENTREE', 'Entrée au terminal'),
        ('SORTIE', 'Sortie du terminal'),
    ]

    escale = models.ForeignKey(Escale, on_delete=models.CASCADE, related_name='mouvements')
    conteneur = models.ForeignKey(Conteneur, on_delete=models.PROTECT, related_name='mouvements')
    type_mouvement = models.CharField(max_length=20, choices=TYPE_CHOICES)
    date_mouvement = models.DateTimeField()
    transporteur = models.ForeignKey(Transporteur, on_delete=models.SET_NULL, null=True, blank=True)
    operateur = models.CharField(max_length=200, blank=True)
    observations = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-date_mouvement']
        verbose_name = "Mouvement de conteneur"

    def __str__(self):
        return f"{self.type_mouvement} - {self.conteneur.numero} ({self.date_mouvement})"


class Alerte(models.Model):
    NIVEAU_CHOICES = [
        ('INFO', 'Information'),
        ('AVERTISSEMENT', 'Avertissement'),
        ('CRITIQUE', 'Critique'),
    ]
    TYPE_CHOICES = [
        ('RETARD', 'Retard'),
        ('AVARIE', 'Avarie cargaison'),
        ('MAINTENANCE', 'Maintenance requise'),
        ('SECURITE', 'Sécurité'),
        ('DOUANE', 'Douane'),
        ('METEO', 'Météo'),
        ('AUTRE', 'Autre'),
    ]

    escale = models.ForeignKey(Escale, on_delete=models.CASCADE, related_name='alertes', null=True, blank=True)
    navire = models.ForeignKey(Navire, on_delete=models.CASCADE, related_name='alertes', null=True, blank=True)
    port = models.ForeignKey(Port, on_delete=models.CASCADE, related_name='alertes', null=True, blank=True)
    niveau = models.CharField(max_length=20, choices=NIVEAU_CHOICES, default='INFO')
    type_alerte = models.CharField(max_length=20, choices=TYPE_CHOICES)
    titre = models.CharField(max_length=200)
    description = models.TextField()
    resolue = models.BooleanField(default=False)
    date_resolution = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = "Alerte"

    def __str__(self):
        return f"[{self.niveau}] {self.titre}"
