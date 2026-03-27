from rest_framework.routers import DefaultRouter
from .views import ConteneurViewSet, TransporteurViewSet
router = DefaultRouter()
router.register(r'conteneurs', ConteneurViewSet)
router.register(r'transporteurs', TransporteurViewSet)
urlpatterns = router.urls
