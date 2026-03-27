from django.db import models

class Port(models.Model):
    nom = models.CharField(max_length=200)
    code_port = models.CharField(max_length=10, unique=True)
    pays = models.CharField(max_length=100)
    ville = models.CharField(max_length=100)
    latitude = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)
    longitude = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)
    capacite_totale = models.IntegerField(help_text="Capacité totale en EVP (équivalent vingt pieds)")
    actif = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['nom']
        verbose_name = "Port"

    def __str__(self):
        return f"{self.nom} ({self.code_port})"


class Quai(models.Model):
    STATUT_CHOICES = [
        ('DISPONIBLE', 'Disponible'),
        ('OCCUPE', 'Occupé'),
        ('MAINTENANCE', 'En maintenance'),
        ('HORS_SERVICE', 'Hors service'),
    ]
    TYPE_CHOICES = [
        ('CONTENEUR', 'Conteneurs'),
        ('VRAC', 'Vrac'),
        ('PETROLIER', 'Pétrolier'),
        ('PASSAGER', 'Passager'),
        ('MIXTE', 'Mixte'),
    ]

    port = models.ForeignKey(Port, on_delete=models.CASCADE, related_name='quais')
    nom = models.CharField(max_length=100)
    numero = models.CharField(max_length=20)
    type_quai = models.CharField(max_length=20, choices=TYPE_CHOICES, default='CONTENEUR')
    longueur_m = models.DecimalField(max_digits=8, decimal_places=2, help_text="Longueur en mètres")
    profondeur_m = models.DecimalField(max_digits=6, decimal_places=2, help_text="Profondeur en mètres")
    capacite_evp = models.IntegerField(help_text="Capacité en EVP")
    statut = models.CharField(max_length=20, choices=STATUT_CHOICES, default='DISPONIBLE')
    equipements = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['port', 'numero']
        unique_together = ['port', 'numero']
        verbose_name = "Quai"

    def __str__(self):
        return f"Quai {self.numero} - {self.port.nom}"
