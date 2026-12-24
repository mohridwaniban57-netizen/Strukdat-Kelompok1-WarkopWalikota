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

    def moh_ridwan_kurangi_stok(self, moh_ridwan_kode, moh_ridwan_jumlah):
        menu = self.moh_ridwan_cari_menu(moh_ridwan_kode)
 
        if menu is None:
            return False, "Menu tidak ditemukan."
        if moh_ridwan_jumlah <= 0:
            return False, "Jumlah harus lebih dari nol."
        if menu.stok < moh_ridwan_jumlah:
            return False, "Stok tidak mencukupi."
 
        menu.stok -= moh_ridwan_jumlah
        if menu.stok == 0:
            self.moh_ridwan_hapus_menu_habis(moh_ridwan_kode)
 
        return True, "Stok berhasil diperbarui."
 
    def moh_ridwan_hapus_menu_habis(self, moh_ridwan_kode):
        # Menghapus node dengan stok 0 dari Singly Linked List.
        sebelumnya = None
        sekarang = self.head
 
        while sekarang is not None:
            if sekarang.kode == moh_ridwan_kode and sekarang.stok == 0:
                if sebelumnya is None:
                    self.head = sekarang.next
                else:
                    sebelumnya.next = sekarang.next
 
                if sekarang == self.tail:
                    self.tail = sebelumnya
 
                sekarang.next = None
                return True
 
            sebelumnya = sekarang
            sekarang = sekarang.next
 
        return False
 
    def moh_ridwan_pulihkan_menu(self, moh_ridwan_kode, moh_ridwan_nama,
                             moh_ridwan_kategori, moh_ridwan_harga, moh_ridwan_jumlah):
        # Dipakai ketika kasir melakukan Undo.
        menu = self.moh_ridwan_cari_menu(moh_ridwan_kode)
 
        if menu is None:
            self.moh_ridwan_tambah_menu(
                moh_ridwan_kode, moh_ridwan_nama, moh_ridwan_kategori,
                moh_ridwan_harga, moh_ridwan_jumlah
            )
        else:
            menu.stok += moh_ridwan_jumlah
 
    def moh_ridwan_jumlah_node(self):
        jumlah = 0
        bantu = self.head
        while bantu is not None:
            jumlah += 1
            bantu = bantu.next
        return jumlah


# =========================
# MODUL 3A - STACK UNDO ITEM
# Penanggung jawab: Nazila Fadliyah
# =========================
 
class NazilaFadliyahCartNode:
    def __init__(self, nazila_fadliyah_kode, nazila_fadliyah_nama, nazila_fadliyah_kategori,
                 nazila_fadliyah_harga, nazila_fadliyah_jumlah):
        self.kode = nazila_fadliyah_kode
        self.nama = nazila_fadliyah_nama
        self.kategori = nazila_fadliyah_kategori
        self.harga = nazila_fadliyah_harga
        self.jumlah = nazila_fadliyah_jumlah
        self.subtotal = nazila_fadliyah_harga * nazila_fadliyah_jumlah
        self.next = None
 
 
class NazilaFadliyahUndoNode:
    def __init__(self, nazila_fadliyah_kode, nazila_fadliyah_nama, nazila_fadliyah_kategori,
                 nazila_fadliyah_harga, nazila_fadliyah_jumlah):
        self.kode = nazila_fadliyah_kode
        self.nama = nazila_fadliyah_nama
        self.kategori = nazila_fadliyah_kategori
        self.harga = nazila_fadliyah_harga
        self.jumlah = nazila_fadliyah_jumlah
        self.next = None


class NazilaFadliyahStack:
    def __init__(self):
        self.top = None
 
    def nazila_fadliyah_push(self, nazila_fadliyah_node):
        nazila_fadliyah_node.next = self.top
        self.top = nazila_fadliyah_node
 
    def nazila_fadliyah_pop(self):
        if self.top is None:
            return None
 
        node_diambil = self.top
        self.top = self.top.next
        node_diambil.next = None
        return node_diambil
 
    def nazila_fadliyah_kosong(self):
        return self.top is None
 
    def nazila_fadliyah_bersihkan(self):
        while self.top is not None:
            self.nazila_fadliyah_pop()
 
 
class NazilaFadliyahCart:
    def __init__(self):
        self.head = None
        self.tail = None
        self.total = 0
        self.total_porsi = 0
 
    def nazila_fadliyah_tambah_item(self, nazila_fadliyah_menu, nazila_fadliyah_jumlah, nazila_fadliyah_stack):
        node_baru = NazilaFadliyahCartNode(
            nazila_fadliyah_menu.kode, nazila_fadliyah_menu.nama, nazila_fadliyah_menu.kategori,
            nazila_fadliyah_menu.harga, nazila_fadliyah_jumlah
        )
 
        if self.head is None:
            self.head = node_baru
            self.tail = node_baru
        else:
            self.tail.next = node_baru
            self.tail = node_baru
 
        self.total += node_baru.subtotal
        self.total_porsi += nazila_fadliyah_jumlah
 
        # Simpan salinan data item ke Stack agar dapat di-Undo.
        aksi_undo = NazilaFadliyahUndoNode(
            nazila_fadliyah_menu.kode, nazila_fadliyah_menu.nama, nazila_fadliyah_menu.kategori,
            nazila_fadliyah_menu.harga, nazila_fadliyah_jumlah
        )
        nazila_fadliyah_stack.nazila_fadliyah_push(aksi_undo)
 
    def nazila_fadliyah_hapus_item_terakhir(self):
        if self.head is None:
            return None
 
        if self.head == self.tail:
            node_hapus = self.head
            self.head = None
            self.tail = None
        else:
            bantu = self.head
            while bantu.next != self.tail:
                bantu = bantu.next
            node_hapus = self.tail
            bantu.next = None
            self.tail = bantu
 
        node_hapus.next = None
        self.total -= node_hapus.subtotal
        self.total_porsi -= node_hapus.jumlah
        return node_hapus
 
    def nazila_fadliyah_tampilkan_keranjang(self):
        print("\n================ KERANJANG ================")
        bantu = self.head
 
        if bantu is None:
            print("Belum ada item pesanan.")
            return
 
        while bantu is not None:
            print("{} - {} x {} = Rp{:,}".format(
                bantu.kode, bantu.nama, bantu.jumlah, bantu.subtotal
            ))
            bantu = bantu.next
 
        print("-------------------------------------------")
        print("Total porsi : {}".format(self.total_porsi))
        print("Total bayar : Rp{:,}".format(self.total))
 
    def nazila_fadliyah_kosongkan(self):
        self.head = None
        self.tail = None
        self.total = 0
        self.total_porsi = 0










































































































































































































































































































































































































































# =========================
# PROGRAM UTAMA / KERANGKA AWAL
# =========================
 
class MohRidwanWarkopApp:
    def __init__(self):
        self.menu = MohRidwanMenuLinkedList()
        self.moh_ridwan_inisialisasi_menu()
 
    def moh_ridwan_inisialisasi_menu(self):
        self.menu.moh_ridwan_tambah_menu(
            104, "Kopi Susu Gula Aren", "Minuman", 15000, 10
        )
        self.menu.moh_ridwan_tambah_menu(
            102, "Es Teh Tarik", "Minuman", 12000, 8
        )
        self.menu.moh_ridwan_tambah_menu(
            107, "Pisang Epe Cokelat Keju", "Makanan", 18000, 5
        )
        self.menu.moh_ridwan_tambah_menu(
            101, "Jalangkote (isi 3)", "Makanan", 10000, 12
        )
 
    def moh_ridwan_menu_utama(self):
        while True:
            print("\n" + "=" * 52)
            print("             WARKOP WALIKOTA")
            print("       SISTEM KASIR DAN ANTREAN DAPUR")
            print("=" * 52)
            print("1. Tampilkan katalog menu")
            print("0. Keluar")
            print("=" * 52)
            pilihan = input("Pilih menu: ").strip()
            if pilihan == "1":
                self.menu.moh_ridwan_tampilkan_menu()
            elif pilihan == "0":
                print("Terima kasih telah menggunakan Warkop Walikota.")
                break
            else:
                print("Pilihan tidak tersedia.")
 
 
aplikasi_warkop = MohRidwanWarkopApp()
aplikasi_warkop.moh_ridwan_menu_utama()
