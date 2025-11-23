from rest_framework import serializers
from .models import Kategori, Aset, Peminjaman

# 1. Serializer untuk Kategori
class KategoriSerializer(serializers.ModelSerializer):
    class Meta:
        model = Kategori
        fields = '__all__'

# 2. Serializer untuk Aset
class AsetSerializer(serializers.ModelSerializer):
    # Challenge: Menampilkan nama kategori saat GET (StringRelatedField)
    # Ini memerlukan __str__ yang baik di model Kategori
    kategori = serializers.StringRelatedField(read_only=True) 
    kategori_id = serializers.PrimaryKeyRelatedField(
        queryset=Kategori.objects.all(), source='kategori', write_only=True
    )
    
    class Meta:
        model = Aset
        fields = ['id', 'kode_aset', 'nama_aset', 'status', 'kategori', 'kategori_id']
        read_only_fields = ['kategori'] # kategori (string) hanya untuk dibaca
        
# 3. Serializer untuk Peminjaman
class PeminjamanSerializer(serializers.ModelSerializer):
    aset_nama = serializers.StringRelatedField(source='aset', read_only=True)
    aset_id = serializers.PrimaryKeyRelatedField(
        queryset=Aset.objects.all(), source='aset', write_only=True
    )
    
    class Meta:
        model = Peminjaman
        fields = '__all__'