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


class MohRidwanMenuLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None
 
    def moh_ridwan_tambah_menu(self, moh_ridwan_kode, moh_ridwan_nama,
                           moh_ridwan_kategori, moh_ridwan_harga, moh_ridwan_stok):
        node_baru = MohRidwanMenuNode(
            moh_ridwan_kode, moh_ridwan_nama, moh_ridwan_kategori,
            moh_ridwan_harga, moh_ridwan_stok
        )
 
        if self.head is None:
            self.head = node_baru
            self.tail = node_baru
        else:
            self.tail.next = node_baru
            self.tail = node_baru
 
    def moh_ridwan_cari_menu(self, moh_ridwan_kode):
        bantu = self.head
        while bantu is not None:
            if bantu.kode == moh_ridwan_kode:
                return bantu
            bantu = bantu.next
        return None
 
    def moh_ridwan_tampilkan_menu(self):
        print("\n================ KATALOG MENU ================")
        print("{:<8} {:<28} {:<12} {:>12} {:>8}".format(
            "KODE", "NAMA MENU", "KATEGORI", "HARGA", "STOK"
        ))
        print("-" * 75)
 
        bantu = self.head
        if bantu is None:
            print("Katalog menu kosong.")
            return
 
        while bantu is not None:
            print("{:<8} {:<28} {:<12} Rp{:>9,} {:>8}".format(
                bantu.kode, bantu.nama, bantu.kategori,
                bantu.harga, bantu.stok
            ))
            bantu = bantu.next
        print("-" * 75)
