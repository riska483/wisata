from django.contrib import admin
from .models import KategoriWisata, TempatWisata, Pengunjung


# Admin Kategori Wisata
@admin.register(KategoriWisata)
class KategoriWisataAdmin(admin.ModelAdmin):
    list_display = ('id', 'nama_kategori')
    search_fields = ('nama_kategori',)


# Admin Tempat Wisata
@admin.register(TempatWisata)
class TempatWisataAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'nama_tempat',
        'kategori',
        'harga_tiket',
        'jam_buka',
        'jam_tutup',
        'created_at'
    )

    list_filter = (
        'kategori',
        'created_at'
    )

    search_fields = (
        'nama_tempat',
        'alamat'
    )

    list_per_page = 10


# Admin Pengunjung
@admin.register(Pengunjung)
class PengunjungAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'nama_pengunjung',
        'tempat_wisata',
        'tanggal_kunjungan',
        'jumlah_tiket'
    )

    list_filter = (
        'tanggal_kunjungan',
        'tempat_wisata'
    )

    search_fields = (
        'nama_pengunjung',
    )

    list_per_page = 10