# ============================================================
# PROYEK AKHIR STRUKTUR DATA - KELOMPOK 1
# WARKOP WALIKOTA - SISTEM KASIR DAN ANTREAN DAPUR
#
# PEMBAGIAN MODUL:
# Moh. Ridwan              : Modul 1 - Singly Linked List Menu
# Nazila Fadliyah          : Modul 3A - Stack Undo Item
# Andika Heru Prasetyo     : Modul 2 - Priority Queue dan Modul 3B - DLL Struk
# Nur Filani               : Modul 4 - Bubble Sort dan File I/O
#
# VARIAN KELOMPOK 1:
# 1. Singly Linked List + hapus_menu_habis()
# 2. Priority Enqueue: pesanan total >= 4 porsi di depan
# 3. Bubble Sort: menu harga termurah dan omzet terbesar
#
# BATASAN:
# Tidak menggunakan import, dict, set, sort(), sorted(),
# collections.deque, queue.Queue, maupun list.pop(0).
# Seluruh ADT dibuat manual menggunakan Node dan pointer.
# ============================================================
 
 
# =========================
# MODUL 1 - SINGLY LINKED LIST
# Penanggung jawab: Moh. Ridwan
# =========================
 
class MohRidwanMenuNode:
    def __init__(self, moh_ridwan_kode, moh_ridwan_nama, moh_ridwan_kategori,
                 moh_ridwan_harga, moh_ridwan_stok):
        self.kode = moh_ridwan_kode
        self.nama = moh_ridwan_nama
        self.kategori = moh_ridwan_kategori
        self.harga = moh_ridwan_harga
        self.stok = moh_ridwan_stok
        self.next = None
