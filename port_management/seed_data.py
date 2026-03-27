import os
import django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'port_management.settings')
django.setup()

from django.contrib.auth.models import User
from ports.models import Port, Quai
from ships.models import Compagnie, Navire
from cargo.models import Conteneur, Transporteur
from operations.models import Escale, MouvementConteneur, Alerte
from django.utils import timezone
from datetime import timedelta

# Superuser
if not User.objects.filter(username='admin').exists():
    User.objects.create_superuser('admin', 'admin@port.com', 'admin123')
    print("✅ Superuser admin créé (password: admin123)")

# Ports
port1 = Port.objects.create(nom="Port Autonome de Dakar", code_port="DAKAR", pays="Sénégal", ville="Dakar", latitude=14.6937, longitude=-17.4441, capacite_totale=350000)
port2 = Port.objects.create(nom="Port d'Abidjan", code_port="ABIDJ", pays="Côte d'Ivoire", ville="Abidjan", latitude=5.2787, longitude=-4.0062, capacite_totale=500000)
port3 = Port.objects.create(nom="Port de Marseille", code_port="MRSLF", pays="France", ville="Marseille", latitude=43.2965, longitude=5.3698, capacite_totale=1200000)
print("✅ 3 Ports créés")

# Quais
for i in range(1, 5):
    Quai.objects.create(port=port1, nom=f"Quai Conteneurs {i}", numero=f"C{i:02d}", type_quai='CONTENEUR', longueur_m=300+i*20, profondeur_m=12+i*0.5, capacite_evp=500*i)
Quai.objects.create(port=port1, nom="Quai Pétrolier", numero="P01", type_quai='PETROLIER', longueur_m=400, profondeur_m=16, capacite_evp=0)
for i in range(1, 4):
    Quai.objects.create(port=port2, nom=f"Quai {i}", numero=f"Q{i:02d}", type_quai='MIXTE', longueur_m=250+i*30, profondeur_m=11, capacite_evp=400*i)
print("✅ Quais créés")

# Compagnies
msc = Compagnie.objects.create(nom="MSC Mediterranean Shipping", code="MSC", pays_origine="Suisse", contact_email="ops@msc.com")
maersk = Compagnie.objects.create(nom="Maersk Line", code="MAERSK", pays_origine="Danemark", contact_email="ops@maersk.com")
cma = Compagnie.objects.create(nom="CMA CGM", code="CMACGM", pays_origine="France", contact_email="ops@cmacgm.com")
print("✅ 3 Compagnies créées")

# Navires
n1 = Navire.objects.create(compagnie=msc, nom="MSC Dakar Express", imo="IMO9876543", mmsi="636090001", type_navire="PORTE_CONTENEUR", pavillon="Liberia", annee_construction=2018, longueur_m=366, largeur_m=51, tirant_eau_m=14.5, capacite_evp=20000, jauge_brute=186000, statut='EN_MER')
n2 = Navire.objects.create(compagnie=maersk, nom="Maersk Senegambia", imo="IMO7654321", mmsi="219001001", type_navire="PORTE_CONTENEUR", pavillon="Danemark", annee_construction=2015, longueur_m=294, largeur_m=32, tirant_eau_m=12.2, capacite_evp=6500, jauge_brute=75000, statut='AU_PORT')
n3 = Navire.objects.create(compagnie=cma, nom="CMA Atlantic Star", imo="IMO5432109", mmsi="228001001", type_navire="CARGO", pavillon="France", annee_construction=2020, longueur_m=200, largeur_m=28, tirant_eau_m=10.5, capacite_evp=2500, jauge_brute=35000, statut='EN_MER')
print("✅ 3 Navires créés")

# Conteneurs
conteneurs_data = [
    ("MSCU1234567", "DRY", "20", 24000, 18500, "MSC", n2, "Électronique grand public"),
    ("MAEU7654321", "DRY", "40", 30480, 22000, "MAERSK", n2, "Textiles et vêtements"),
    ("CMAU9876543", "REEFER", "40", 27000, 15000, "CMA CGM", None, "Produits alimentaires frais"),
    ("MSCU2345678", "HIGH_CUBE", "40", 30480, 28000, "MSC", None, "Mobilier"),
    ("TCKU1111111", "DRY", "20", 24000, 20000, "Transamerica", None, "Cacao en fèves", ),
    ("HLXU5555555", "TANK", "20", 24000, 22000, "Hapag-Lloyd", None, "Produits chimiques"),
]
for num, typ, taille, pmax, pact, prop, nav, desc in conteneurs_data:
    Conteneur.objects.create(numero=num, type_conteneur=typ, taille=taille, poids_max_kg=pmax, poids_actuel_kg=pact, proprietaire=prop, navire_actuel=nav, description_cargaison=desc, statut='EN_TRANSIT' if nav else 'AU_PORT')
print("✅ 6 Conteneurs créés")

# Transporteurs
Transporteur.objects.create(nom="Dakar Transport SA", immatriculation="DK-5678-T", type_transport="CAMION", capacite_evp=2, chauffeur="Ousmane Diallo", contact_tel="+221 77 123 45 67")
Transporteur.objects.create(nom="Abidjan Logistics", immatriculation="AB-1234-L", type_transport="CAMION", capacite_evp=3, chauffeur="Kofi Asante", contact_tel="+225 07 987 65 43")
Transporteur.objects.create(nom="Rail Cargo West Africa", immatriculation="RCWA-TRAIN-01", type_transport="TRAIN", capacite_evp=100, chauffeur="N/A")
print("✅ 3 Transporteurs créés")

# Escales
quai = Quai.objects.filter(port=port1, type_quai='CONTENEUR').first()
e1 = Escale.objects.create(
    navire=n2, port=port1, quai=quai,
    numero_escale="ESC-DAK-2024-001",
    date_arrivee_prevue=timezone.now() - timedelta(hours=12),
    date_arrivee_reelle=timezone.now() - timedelta(hours=11),
    date_depart_prevue=timezone.now() + timedelta(hours=12),
    statut='EN_COURS',
    motif='Chargement/Déchargement',
    evp_charge=450, evp_decharge=380
)
e2 = Escale.objects.create(
    navire=n1, port=port1,
    numero_escale="ESC-DAK-2024-002",
    date_arrivee_prevue=timezone.now() + timedelta(days=2),
    date_depart_prevue=timezone.now() + timedelta(days=3),
    statut='PLANIFIEE', motif='Chargement', evp_charge=800
)
print("✅ 2 Escales créées")

# Alertes
Alerte.objects.create(
    escale=e1, navire=n2, port=port1,
    niveau='AVERTISSEMENT', type_alerte='RETARD',
    titre='Retard prévu au départ',
    description='En raison de conditions météorologiques défavorables, le départ est retardé de 3 heures.'
)
Alerte.objects.create(
    port=port1, niveau='CRITIQUE', type_alerte='SECURITE',
    titre='Inspection douanière urgente',
    description='Conteneur HLXU5555555 flagué pour inspection douanière - matières dangereuses.'
)
print("✅ 2 Alertes créées")
print("\n🚀 Données de test créées avec succès!")
print("📋 Credentials admin: username=admin, password=admin123")
