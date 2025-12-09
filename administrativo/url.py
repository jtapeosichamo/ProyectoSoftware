from django.urls import path, include
from rest_framework.routers import DefaultRouter

from .views import UsuarioViewSet, FavoritoViewSet

router = DefaultRouter()
router.register(r'usuarios', UsuarioViewSet)
router.register(r'favoritos', FavoritoViewSet)

urlpatterns = [
    path('', include(router.urls)),
]