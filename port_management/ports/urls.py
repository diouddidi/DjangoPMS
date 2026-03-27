from rest_framework.routers import DefaultRouter
from .views import PortViewSet, QuaiViewSet
router = DefaultRouter()
router.register(r'ports', PortViewSet)
router.register(r'quais', QuaiViewSet)
urlpatterns = router.urls
