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
# MODUL 2 - PRIORITY QUEUE
# MODUL 3B - DOUBLY LINKED LIST RIWAYAT STRUK
# Penanggung jawab: Andika Heru Prasetyo
# =========================

class AndikaHeruPrasetyoOrderNode:
    def __init__(self, andika_heru_prasetyo_nomor, andika_heru_prasetyo_pelanggan,
                 andika_heru_prasetyo_detail, andika_heru_prasetyo_total,
                 andika_heru_prasetyo_porsi, andika_heru_prasetyo_prioritas):
        self.nomor = andika_heru_prasetyo_nomor
        self.pelanggan = andika_heru_prasetyo_pelanggan
        self.detail = andika_heru_prasetyo_detail
        self.total = andika_heru_prasetyo_total
        self.porsi = andika_heru_prasetyo_porsi
        self.prioritas = andika_heru_prasetyo_prioritas
        self.next = None


class AndikaHeruPrasetyoPriorityQueue:
    def __init__(self):
        self.head = None
        self.tail = None

    def andika_heru_prasetyo_enqueue(self, andika_heru_prasetyo_node):
        # Pesanan >= 4 porsi masuk ke depan.
        if self.head is None:
            self.head = andika_heru_prasetyo_node
            self.tail = andika_heru_prasetyo_node
            return

        if andika_heru_prasetyo_node.prioritas:
            if not self.head.prioritas:
                andika_heru_prasetyo_node.next = self.head
                self.head = andika_heru_prasetyo_node
                return

            # Sisipkan setelah kelompok prioritas yang sudah ada.
            bantu = self.head
            while bantu.next is not None and bantu.next.prioritas:
                bantu = bantu.next

            andika_heru_prasetyo_node.next = bantu.next
            bantu.next = andika_heru_prasetyo_node

            if andika_heru_prasetyo_node.next is None:
                self.tail = andika_heru_prasetyo_node
        else:
            self.tail.next = andika_heru_prasetyo_node
            self.tail = andika_heru_prasetyo_node

    def andika_heru_prasetyo_dequeue(self):
        if self.head is None:
            return None

        node_diambil = self.head
        self.head = self.head.next

        if self.head is None:
            self.tail = None

        node_diambil.next = None
        return node_diambil

    def andika_heru_prasetyo_peek(self):
        return self.head

    def andika_heru_prasetyo_tampilkan_antrean(self):
        print("\n================ ANTREAN DAPUR ================")
        bantu = self.head

        if bantu is None:
            print("Belum ada antrean.")
            return

        while bantu is not None:
            status = "PRIORITAS" if bantu.prioritas else "NORMAL"
            print("Pesanan #{} | {} | {} porsi | Rp{:,}".format(
                bantu.nomor, bantu.pelanggan, bantu.porsi, bantu.total
            ))
            print("  Status: {}".format(status))
            bantu = bantu.next


class AndikaHeruPrasetyoReceiptNode:
    def __init__(self, andika_heru_prasetyo_nomor, andika_heru_prasetyo_pelanggan,
                 andika_heru_prasetyo_detail, andika_heru_prasetyo_total,
                 andika_heru_prasetyo_porsi):
        self.nomor = andika_heru_prasetyo_nomor
        self.pelanggan = andika_heru_prasetyo_pelanggan
        self.detail = andika_heru_prasetyo_detail
        self.total = andika_heru_prasetyo_total
        self.porsi = andika_heru_prasetyo_porsi
        self.prev = None
        self.next = None


class AndikaHeruPrasetyoReceiptHistory:
    def __init__(self):
        self.head = None
        self.tail = None

    def andika_heru_prasetyo_tambah_struk(self, andika_heru_prasetyo_node):
        if self.head is None:
            self.head = andika_heru_prasetyo_node
            self.tail = andika_heru_prasetyo_node
        else:
            andika_heru_prasetyo_node.prev = self.tail
            self.tail.next = andika_heru_prasetyo_node
            self.tail = andika_heru_prasetyo_node

    def andika_heru_prasetyo_tampilkan_maju(self):
        print("\n================ RIWAYAT STRUK (MAJU) ================")
        bantu = self.head

        if bantu is None:
            print("Belum ada riwayat struk.")
            return

        while bantu is not None:
            print("Struk #{} | {} | Rp{:,}".format(
                bantu.nomor, bantu.pelanggan, bantu.total
            ))
            bantu = bantu.next

    def andika_heru_prasetyo_tampilkan_mundur(self):
        print("\n================ RIWAYAT STRUK (MUNDUR) ================")
        bantu = self.tail

        if bantu is None:
            print("Belum ada riwayat struk.")
            return

        while bantu is not None:
            print("Struk #{} | {} | Rp{:,}".format(
                bantu.nomor, bantu.pelanggan, bantu.total
            ))
            bantu = bantu.prev


# =========================
# MODUL 4 - BUBBLE SORT DAN FILE I/O
# Penanggung jawab: Nur Filani
# =========================

class NurFilaniSalesNode:
    def __init__(self, nur_filani_nomor, nur_filani_pelanggan, nur_filani_total,
                 nur_filani_porsi):
        self.nomor = nur_filani_nomor
        self.pelanggan = nur_filani_pelanggan
        self.total = nur_filani_total
        self.porsi = nur_filani_porsi
        self.next = None


class NurFilaniSalesList:
    def __init__(self):
        self.head = None
        self.tail = None

    def nur_filani_tambah_transaksi(self, nur_filani_nomor, nur_filani_pelanggan,
                                    nur_filani_total, nur_filani_porsi):
        node_baru = NurFilaniSalesNode(
            nur_filani_nomor, nur_filani_pelanggan, nur_filani_total, nur_filani_porsi
        )

        if self.head is None:
            self.head = node_baru
            self.tail = node_baru
        else:
            self.tail.next = node_baru
            self.tail = node_baru


class NurFilaniBubbleSort:
    def nur_filani_urut_menu_termurah(self, nur_filani_menu):
        # Bubble Sort manual: harga terkecil ke terbesar.
        if nur_filani_menu.head is None:
            return

        berubah = True
        while berubah:
            berubah = False
            sekarang = nur_filani_menu.head

            while sekarang is not None and sekarang.next is not None:
                berikutnya = sekarang.next

                if sekarang.harga > berikutnya.harga:
                    # Tukar DATA antarnode, bukan memakai sorted().
                    sementara = (
                        sekarang.kode, sekarang.nama, sekarang.kategori,
                        sekarang.harga, sekarang.stok
                    )
                    sekarang.kode = berikutnya.kode
                    sekarang.nama = berikutnya.nama
                    sekarang.kategori = berikutnya.kategori
                    sekarang.harga = berikutnya.harga
                    sekarang.stok = berikutnya.stok

                    berikutnya.kode = sementara[0]
                    berikutnya.nama = sementara[1]
                    berikutnya.kategori = sementara[2]
                    berikutnya.harga = sementara[3]
                    berikutnya.stok = sementara[4]
                    berubah = True

                sekarang = sekarang.next

    def nur_filani_urut_omzet_terbesar(self, nur_filani_transaksi):
        # Bubble Sort manual: omzet terbesar ke terkecil.
        if nur_filani_transaksi.head is None:
            return

        berubah = True
        while berubah:
            berubah = False
            sekarang = nur_filani_transaksi.head

            while sekarang is not None and sekarang.next is not None:
                berikutnya = sekarang.next

                if sekarang.total < berikutnya.total:
                    sementara = (
                        sekarang.nomor, sekarang.pelanggan,
                        sekarang.total, sekarang.porsi
                    )
                    sekarang.nomor = berikutnya.nomor
                    sekarang.pelanggan = berikutnya.pelanggan
                    sekarang.total = berikutnya.total
                    sekarang.porsi = berikutnya.porsi

                    berikutnya.nomor = sementara[0]
                    berikutnya.pelanggan = sementara[1]
                    berikutnya.total = sementara[2]
                    berikutnya.porsi = sementara[3]
                    berubah = True

                sekarang = sekarang.next

    def nur_filani_tampilkan_laporan(self, nur_filani_transaksi):
        print("\n========== LAPORAN OMZET TERBESAR ==========")
        bantu = nur_filani_transaksi.head

        if bantu is None:
            print("Belum ada transaksi.")
            return

        peringkat = 1
        while bantu is not None:
            print("{}. Pesanan #{} | {} | {} porsi | Rp{:,}".format(
                peringkat, bantu.nomor, bantu.pelanggan,
                bantu.porsi, bantu.total
            ))
            peringkat += 1
            bantu = bantu.next

    def nur_filani_simpan_file(self, nur_filani_transaksi, nur_filani_total_omzet,
                               nur_filani_jumlah_transaksi):
        # File I/O menggunakan open bawaan Python, tanpa import.
        file_laporan = open(
            "laporan_warkop_walikota.txt", "w", encoding="utf-8"
        )

        file_laporan.write("==================================================\n")
        file_laporan.write("         LAPORAN WARKOP WALIKOTA\n")
        file_laporan.write("==================================================\n")
        file_laporan.write("Jumlah transaksi : {}\n".format(
            nur_filani_jumlah_transaksi
        ))
        file_laporan.write("Total omzet      : Rp{:,}\n".format(
            nur_filani_total_omzet
        ))
        file_laporan.write("URUTAN OMZET TERBESAR\n")
        file_laporan.write("--------------------------------------------------\n")

        bantu = nur_filani_transaksi.head
        peringkat = 1

        while bantu is not None:
            file_laporan.write(
                "{}. Pesanan #{} | {} | {} porsi | Rp{:,}\n".format(
                    peringkat, bantu.nomor, bantu.pelanggan,
                    bantu.porsi, bantu.total
                )
            )
            peringkat += 1
            bantu = bantu.next

        file_laporan.write("--------------------------------------------------\n")
        file_laporan.write("Laporan dibuat melalui program Warkop Walikota.\n")
        file_laporan.close()























































































































































































































def moh_ridwan_tutup_kasir(self):
        print("\n========== TUTUP KASIR ==========")
        print("Jumlah transaksi : {}".format(self.jumlah_transaksi))
        print("Total omzet      : Rp{:,}".format(self.total_omzet))
 
        # Bubble Sort menu termurah ke termahal.
        self.sorting.nur_filani_urut_menu_termurah(self.menu)
        print("\nKatalog setelah Bubble Sort (harga termurah):")
        self.menu.moh_ridwan_tampilkan_menu()
 
        # Bubble Sort transaksi omzet terbesar ke terkecil.
        self.sorting.nur_filani_urut_omzet_terbesar(self.transaksi)
        self.sorting.nur_filani_tampilkan_laporan(self.transaksi)
 
        self.sorting.nur_filani_simpan_file(
            self.transaksi, self.total_omzet, self.jumlah_transaksi
        )
 
    def moh_ridwan_menu_utama(self):
        while True:
            print("\n")
            print("=" * 52)
            print("             WARKOP WALIKOTA")
            print("       SISTEM KASIR DAN ANTREAN DAPUR")
            print("=" * 52)
            print("1. Tampilkan katalog menu")
            print("2. Buat pesanan / transaksi")
            print("3. Lihat antrean dapur")
            print("4. Proses pesanan dapur")
            print("5. Lihat riwayat struk")
            print("6. Tutup kasir dan buat laporan")
            print("0. Keluar")
            print("=" * 52)
 
            pilihan = input("Pilih menu: ").strip()
 
            if pilihan == "1":
                self.menu.moh_ridwan_tampilkan_menu()
            elif pilihan == "2":
                self.moh_ridwan_tambah_pesanan()
            elif pilihan == "3":
                self.antrean.andika_heru_prasetyo_tampilkan_antrean()
            elif pilihan == "4":
                self.moh_ridwan_proses_antrean_dapur()
            elif pilihan == "5":
                self.moh_ridwan_tampilkan_riwayat()
            elif pilihan == "6":
                self.moh_ridwan_tutup_kasir()
            elif pilihan == "0":
                print("Terima kasih telah menggunakan Warkop Walikota.")
                break
            else:
                print("Pilihan tidak tersedia. Silakan coba lagi.")
 
 
# Menjalankan aplikasi.
# Tidak memerlukan import atau fungsi main tambahan.
aplikasi_warkop = MohRidwanWarkopApp()
aplikasi_warkop.moh_ridwan_menu_utama()






















































































































































































































# =========================
# PROGRAM UTAMA / KERANGKA AWAL
# =========================
 
class MohRidwanWarkopApp:
    def __init__(self):
        self.menu = MohRidwanMenuLinkedList()
        self.stack_undo = NazilaFadliyahStack()
        self.antrean = AndikaHeruPrasetyoPriorityQueue()
        self.riwayat = AndikaHeruPrasetyoReceiptHistory()
        self.nomor_pesanan = 1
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

    def moh_ridwan_tambah_pesanan(self):
        keranjang = NazilaFadliyahCart()

        while True:
            self.menu.moh_ridwan_tampilkan_menu()
            print("Ketik 0 pada kode menu untuk selesai memilih.")
            kode_input = input("Masukkan kode menu: ").strip()

            if kode_input == "0":
                break

            if not kode_input.isdigit():
                print("Kode harus berupa angka.")
                continue

            kode = int(kode_input)
            menu_dipilih = self.menu.moh_ridwan_cari_menu(kode)

            if menu_dipilih is None:
                print("Menu tidak ditemukan atau stoknya habis.")
                continue

            jumlah_input = input("Jumlah porsi: ").strip()
            if not jumlah_input.isdigit() or int(jumlah_input) <= 0:
                print("Jumlah harus berupa angka lebih dari nol.")
                continue

            jumlah = int(jumlah_input)

            if menu_dipilih.stok < jumlah:
                print("Stok tidak cukup. Stok tersedia:", menu_dipilih.stok)
                continue

            # Simpan stok awal untuk berjaga-jaga jika proses gagal.
            kode_menu = menu_dipilih.kode
            nama_menu = menu_dipilih.nama
            kategori_menu = menu_dipilih.kategori
            harga_menu = menu_dipilih.harga

            berhasil, pesan = self.menu.moh_ridwan_kurangi_stok(kode, jumlah)
            if berhasil:
                keranjang.nazila_fadliyah_tambah_item(
                    menu_dipilih if menu_dipilih is not None else
                    MohRidwanMenuNode(kode_menu, nama_menu, kategori_menu,
                                      harga_menu, 0),
                    jumlah, self.stack_undo
                )
                print(pesan)
                if self.menu.moh_ridwan_cari_menu(kode) is None:
                    print("Stok menu habis: node otomatis dihapus dari Linked List.")
            else:
                print(pesan)

            keranjang.nazila_fadliyah_tampilkan_keranjang()

            pilihan = input("Undo item terakhir? (y/t): ").strip().lower()
            if pilihan == "y":
                self.moh_ridwan_undo_item(keranjang)

        if keranjang.head is None:
            print("Tidak ada pesanan yang disimpan.")
            return

        keranjang.nazila_fadliyah_tampilkan_keranjang()
        konfirmasi = input("Konfirmasi pembayaran? (y/t): ").strip().lower()

        if konfirmasi != "y":
            print("Pesanan dibatalkan. Mengembalikan stok...")
            while not self.stack_undo.nazila_fadliyah_kosong():
                aksi = self.stack_undo.nazila_fadliyah_pop()
                self.menu.moh_ridwan_pulihkan_menu(
                    aksi.kode, aksi.nama, aksi.kategori,
                    aksi.harga, aksi.jumlah
                )
            keranjang.nazila_fadliyah_kosongkan()
            return

        pelanggan = input("Nama pelanggan: ").strip()
        if pelanggan == "":
            pelanggan = "Pelanggan Umum"

        self.moh_ridwan_proses_checkout(keranjang, pelanggan)

    def moh_ridwan_undo_item(self, keranjang):
        aksi = self.stack_undo.nazila_fadliyah_pop()

        if aksi is None:
            print("Tidak ada item yang dapat di-Undo.")
            return

        item_dihapus = keranjang.nazila_fadliyah_hapus_item_terakhir()

        if item_dihapus is not None:
            self.menu.moh_ridwan_pulihkan_menu(
                aksi.kode, aksi.nama, aksi.kategori,
                aksi.harga, aksi.jumlah
            )
            print("Undo berhasil: {} x {} dikembalikan.".format(
                aksi.nama, aksi.jumlah
            ))

    def moh_ridwan_buat_detail_struk(self, keranjang):
        detail = ""
        bantu = keranjang.head

        while bantu is not None:
            detail += "{} x {} = Rp{:,}; ".format(
                bantu.nama, bantu.jumlah, bantu.subtotal
            )
            bantu = bantu.next

        return detail

    def moh_ridwan_proses_checkout(self, keranjang, pelanggan):
        nomor = self.nomor_pesanan
        detail = self.moh_ridwan_buat_detail_struk(keranjang)
        total = keranjang.total
        porsi = keranjang.total_porsi
        prioritas = porsi >= 4

        node_antrean = AndikaHeruPrasetyoOrderNode(
            nomor, pelanggan, detail, total, porsi, prioritas
        )
        self.antrean.andika_heru_prasetyo_enqueue(node_antrean)

        node_struk = AndikaHeruPrasetyoReceiptNode(
            nomor, pelanggan, detail, total, porsi
        )
        self.riwayat.andika_heru_prasetyo_tambah_struk(node_struk)

        print("\n================ STRUK PEMBAYARAN ================")
        print("Nomor pesanan :", nomor)
        print("Pelanggan     :", pelanggan)
        print("Detail        :", detail)
        print("Total porsi   :", porsi)
        print("Total bayar   : Rp{:,}".format(total))
        print("Status antrean:", "PRIORITAS" if prioritas else "NORMAL")
        print("==================================================")

        if prioritas:
            print("Pesanan minimal 4 porsi: masuk antrean paling depan.")
        else:
            print("Pesanan masuk antrean normal.")

        self.nomor_pesanan += 1
        keranjang.nazila_fadliyah_kosongkan()
        self.stack_undo.nazila_fadliyah_bersihkan()

    def moh_ridwan_proses_antrean_dapur(self):
        self.antrean.andika_heru_prasetyo_tampilkan_antrean()
        pilihan = input("\nProses pesanan berikutnya? (y/t): ").strip().lower()

        if pilihan == "y":
            pesanan = self.antrean.andika_heru_prasetyo_dequeue()
            if pesanan is None:
                print("Tidak ada pesanan di antrean.")
            else:
                print("\nPesanan #{} milik {} sedang diproses.".format(
                    pesanan.nomor, pesanan.pelanggan
                ))
                print("Detail:", pesanan.detail)
                print("Pesanan selesai diproses.")

    def moh_ridwan_tampilkan_riwayat(self):
        print("\n1. Lihat riwayat dari awal ke akhir")
        print("2. Lihat riwayat dari akhir ke awal")
        pilihan = input("Pilih: ").strip()

        if pilihan == "1":
            self.riwayat.andika_heru_prasetyo_tampilkan_maju()
        elif pilihan == "2":
            self.riwayat.andika_heru_prasetyo_tampilkan_mundur()
        else:
            print("Pilihan tidak valid.")
 
    def moh_ridwan_menu_utama(self):
        while True:
            print("\n" + "=" * 52)
            print("             WARKOP WALIKOTA")
            print("       SISTEM KASIR DAN ANTREAN DAPUR")
            print("=" * 52)
            print("1. Tampilkan katalog menu")
            print("2. Buat pesanan / transaksi")
            print("3. Lihat antrean dapur")
            print("4. Proses pesanan dapur")
            print("5. Lihat riwayat struk")
            print("0. Keluar")
            print("=" * 52)
            pilihan = input("Pilih menu: ").strip()
            if pilihan == "1":
                self.menu.moh_ridwan_tampilkan_menu()
            elif pilihan == "2":
                self.moh_ridwan_tambah_pesanan()
            elif pilihan == "3":
                self.antrean.andika_heru_prasetyo_tampilkan_antrean()
            elif pilihan == "4":
                self.moh_ridwan_proses_antrean_dapur()
            elif pilihan == "5":
                self.moh_ridwan_tampilkan_riwayat()
            elif pilihan == "0":
                print("Terima kasih telah menggunakan Warkop Walikota.")
                break
            else:
                print("Pilihan tidak tersedia.")
 
 
aplikasi_warkop = MohRidwanWarkopApp()
aplikasi_warkop.moh_ridwan_menu_utama()
