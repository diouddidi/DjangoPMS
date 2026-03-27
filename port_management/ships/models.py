from django.db import models

class Compagnie(models.Model):
    nom = models.CharField(max_length=200)
    code = models.CharField(max_length=10, unique=True)
    pays_origine = models.CharField(max_length=100)
    contact_email = models.EmailField(blank=True)
    contact_tel = models.CharField(max_length=30, blank=True)
    actif = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Compagnie maritime"

    def __str__(self):
        return f"{self.nom} ({self.code})"


class Navire(models.Model):
    TYPE_CHOICES = [
        ('PORTE_CONTENEUR', 'Porte-conteneurs'),
        ('PETROLIER', 'Pétrolier'),
        ('VRAQUIER', 'Vraquier'),
        ('FERRY', 'Ferry/Passager'),
        ('CARGO', 'Cargo général'),
        ('CHIMQUIER', 'Chimquier'),
    ]
    STATUT_CHOICES = [
        ('EN_MER', 'En mer'),
        ('AU_PORT', 'Au port'),
        ('EN_REPARATION', 'En réparation'),
        ('DESACTIVE', 'Désactivé'),
    ]

    compagnie = models.ForeignKey(Compagnie, on_delete=models.PROTECT, related_name='navires')
    nom = models.CharField(max_length=200)
    imo = models.CharField(max_length=20, unique=True, help_text="Numéro IMO du navire")
    mmsi = models.CharField(max_length=15, unique=True, null=True, blank=True)
    type_navire = models.CharField(max_length=30, choices=TYPE_CHOICES)
    pavillon = models.CharField(max_length=100)
    annee_construction = models.IntegerField()
    longueur_m = models.DecimalField(max_digits=8, decimal_places=2)
    largeur_m = models.DecimalField(max_digits=6, decimal_places=2)
    tirant_eau_m = models.DecimalField(max_digits=5, decimal_places=2)
    capacite_evp = models.IntegerField(null=True, blank=True)
    jauge_brute = models.DecimalField(max_digits=12, decimal_places=2)
    statut = models.CharField(max_length=20, choices=STATUT_CHOICES, default='EN_MER')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['nom']
        verbose_name = "Navire"

    def __str__(self):
        return f"{self.nom} (IMO: {self.imo})"
