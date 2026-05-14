from django.db import models


# Kategori Wisata
class KategoriWisata(models.Model):
    nama_kategori = models.CharField(max_length=100)

    def __str__(self):
        return self.nama_kategori
    class Meta:
        verbose_name_plural = "Kategori Wisata"


# Data Tempat Wisata
class TempatWisata(models.Model):
    nama_tempat = models.CharField(max_length=150)
    kategori = models.ForeignKey(
        KategoriWisata,
        on_delete=models.CASCADE
    )

    deskripsi = models.TextField()

    alamat = models.TextField()

    latitude = models.FloatField()
    longitude = models.FloatField()

    harga_tiket = models.IntegerField()

    jam_buka = models.TimeField()
    jam_tutup = models.TimeField()

    gambar = models.ImageField(
        upload_to='wisata/',
        blank=True,
        null=True
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.nama_tempat
    class Meta:
        verbose_name_plural = "Tempat Wisata"


# Data Pengunjung
class Pengunjung(models.Model):
    tempat_wisata = models.ForeignKey(
        TempatWisata,
        on_delete=models.CASCADE
    )

    nama_pengunjung = models.CharField(max_length=100)

    tanggal_kunjungan = models.DateField()

    jumlah_tiket = models.IntegerField(default=1)

    def __str__(self):
        return self.nama_pengunjung
    class Meta:
        verbose_name_plural = "Pengunjung"