from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import KategoriViewSet, AsetViewSet, PeminjamanViewSet

# 1. Buat Router
router = DefaultRouter()

# 2. Daftarkan Ketiga ViewSet
router.register(r'kategori', KategoriViewSet, basename='kategori')
router.register(r'aset', AsetViewSet, basename='aset')
router.register(r'peminjaman', PeminjamanViewSet, basename='peminjaman')

# 3. Sertakan URL Router
urlpatterns = [
    path('', include(router.urls)),
]