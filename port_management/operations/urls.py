from rest_framework.routers import DefaultRouter
from .views import EscaleViewSet, MouvementConteneurViewSet, AlerteViewSet
router = DefaultRouter()
router.register(r'escales', EscaleViewSet)
router.register(r'mouvements', MouvementConteneurViewSet)
router.register(r'alertes', AlerteViewSet)
urlpatterns = router.urls
