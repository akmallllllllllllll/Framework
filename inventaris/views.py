from django.shortcuts import render
from rest_framework import viewsets
from .serializers import KategoriSerializer, AsetSerializer, PeminjamanSerializer
from .models import Kategori, Aset, Peminjaman

# ViewSet 1: Kategori
class KategoriViewSet(viewsets.ModelViewSet):
    queryset = Kategori.objects.all()
    serializer_class = KategoriSerializer

# ViewSet 2: Aset
class AsetViewSet(viewsets.ModelViewSet):
    queryset = Aset.objects.all().order_by('kode_aset')
    serializer_class = AsetSerializer

# ViewSet 3: Peminjaman
class PeminjamanViewSet(viewsets.ModelViewSet):
    queryset = Peminjaman.objects.all()
    serializer_class = PeminjamanSerializer
