from django.db import models

class Kategori(models.Model):
    # Model 1: Kategori
    nama = models.CharField(max_length=100, unique=True)
    deskripsi = models.TextField(blank=True)

    def __str__(self):
        return self.nama

class Aset(models.Model):
    # Model 2: Aset, terhubung ke Kategori
    STATUS_CHOICES = [
        ('Tersedia', 'Tersedia'),
        ('Dipinjam', 'Dipinjam'),
        ('Perbaikan', 'Perbaikan'),
    ]

    kode_aset = models.CharField(max_length=50, unique=True)
    nama_aset = models.CharField(max_length=255)
    # Relasi ForeignKey ke Kategori
    kategori = models.ForeignKey(Kategori, on_delete=models.CASCADE) 
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='Tersedia')

    def __str__(self):
        return f"{self.kode_aset} - {self.nama_aset}"

class Peminjaman(models.Model):
    # Model 3: Peminjaman, terhubung ke Aset
    # Relasi ForeignKey ke Aset
    aset = models.ForeignKey(Aset, on_delete=models.CASCADE) 
    nama_peminjam = models.CharField(max_length=255)
    tanggal_pinjam = models.DateField(auto_now_add=True)
    tanggal_kembali_est = models.DateField()
    tanggal_kembali_aktual = models.DateField(null=True, blank=True)

    def __str__(self):
        return f"Peminjaman {self.aset.nama_aset} oleh {self.nama_peminjam}"