from rest_framework.routers import DefaultRouter
from .views import CompagnieViewSet, NavireViewSet
router = DefaultRouter()
router.register(r'compagnies', CompagnieViewSet)
router.register(r'navires', NavireViewSet)
urlpatterns = router.urls
