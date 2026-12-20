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

class RidwanMenuNode:
    def __init__(self, ridwan_kode, ridwan_nama, ridwan_kategori,
                 ridwan_harga, ridwan_stok):
        self.kode = ridwan_kode
        self.nama = ridwan_nama
        self.kategori = ridwan_kategori
        self.harga = ridwan_harga
        self.stok = ridwan_stok
        self.next = None


class RidwanMenuLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None

    def ridwan_tambah_menu(self, ridwan_kode, ridwan_nama,
                           ridwan_kategori, ridwan_harga, ridwan_stok):
        node_baru = RidwanMenuNode(
            ridwan_kode, ridwan_nama, ridwan_kategori,
            ridwan_harga, ridwan_stok
        )

        if self.head is None:
            self.head = node_baru
            self.tail = node_baru
        else:
            self.tail.next = node_baru
            self.tail = node_baru

    def ridwan_cari_menu(self, ridwan_kode):
        bantu = self.head
        while bantu is not None:
            if bantu.kode == ridwan_kode:
                return bantu
            bantu = bantu.next
        return None

    def ridwan_tampilkan_menu(self):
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

    def ridwan_kurangi_stok(self, ridwan_kode, ridwan_jumlah):
        menu = self.ridwan_cari_menu(ridwan_kode)

        if menu is None:
            return False, "Menu tidak ditemukan."
        if ridwan_jumlah <= 0:
            return False, "Jumlah harus lebih dari nol."
        if menu.stok < ridwan_jumlah:
            return False, "Stok tidak mencukupi."

        menu.stok -= ridwan_jumlah
        if menu.stok == 0:
            self.ridwan_hapus_menu_habis(ridwan_kode)

        return True, "Stok berhasil diperbarui."

    def ridwan_hapus_menu_habis(self, ridwan_kode):
        # Menghapus node dengan stok 0 dari Singly Linked List.
        sebelumnya = None
        sekarang = self.head

        while sekarang is not None:
            if sekarang.kode == ridwan_kode and sekarang.stok == 0:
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

    def ridwan_pulihkan_menu(self, ridwan_kode, ridwan_nama,
                             ridwan_kategori, ridwan_harga, ridwan_jumlah):
        # Dipakai ketika kasir melakukan Undo.
        menu = self.ridwan_cari_menu(ridwan_kode)

        if menu is None:
            self.ridwan_tambah_menu(
                ridwan_kode, ridwan_nama, ridwan_kategori,
                ridwan_harga, ridwan_jumlah
            )
        else:
            menu.stok += ridwan_jumlah

    def ridwan_jumlah_node(self):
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

class NazilaCartNode:
    def __init__(self, nazila_kode, nazila_nama, nazila_kategori,
                 nazila_harga, nazila_jumlah):
        self.kode = nazila_kode
        self.nama = nazila_nama
        self.kategori = nazila_kategori
        self.harga = nazila_harga
        self.jumlah = nazila_jumlah
        self.subtotal = nazila_harga * nazila_jumlah
        self.next = None


class NazilaUndoNode:
    def __init__(self, nazila_kode, nazila_nama, nazila_kategori,
                 nazila_harga, nazila_jumlah):
        self.kode = nazila_kode
        self.nama = nazila_nama
        self.kategori = nazila_kategori
        self.harga = nazila_harga
        self.jumlah = nazila_jumlah
        self.next = None


class NazilaStack:
    def __init__(self):
        self.top = None

    def nazila_push(self, nazila_node):
        nazila_node.next = self.top
        self.top = nazila_node

    def nazila_pop(self):
        if self.top is None:
            return None

        node_diambil = self.top
        self.top = self.top.next
        node_diambil.next = None
        return node_diambil

    def nazila_kosong(self):
        return self.top is None

    def nazila_bersihkan(self):
        while self.top is not None:
            self.nazila_pop()


class NazilaCart:
    def __init__(self):
        self.head = None
        self.tail = None
        self.total = 0
        self.total_porsi = 0

    def nazila_tambah_item(self, nazila_menu, nazila_jumlah, nazila_stack):
        node_baru = NazilaCartNode(
            nazila_menu.kode, nazila_menu.nama, nazila_menu.kategori,
            nazila_menu.harga, nazila_jumlah
        )

        if self.head is None:
            self.head = node_baru
            self.tail = node_baru
        else:
            self.tail.next = node_baru
            self.tail = node_baru

        self.total += node_baru.subtotal
        self.total_porsi += nazila_jumlah

        # Simpan salinan data item ke Stack agar dapat di-Undo.
        aksi_undo = NazilaUndoNode(
            nazila_menu.kode, nazila_menu.nama, nazila_menu.kategori,
            nazila_menu.harga, nazila_jumlah
        )
        nazila_stack.nazila_push(aksi_undo)

    def nazila_hapus_item_terakhir(self):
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

    def nazila_tampilkan_keranjang(self):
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

    def nazila_kosongkan(self):
        self.head = None
        self.tail = None
        self.total = 0
        self.total_porsi = 0


# =========================
# MODUL 2 - PRIORITY QUEUE
# MODUL 3B - DOUBLY LINKED LIST RIWAYAT STRUK
# Penanggung jawab: Andika Heru Prasetyo
# =========================

class AndikaOrderNode:
    def __init__(self, andika_nomor, andika_pelanggan,
                 andika_detail, andika_total, andika_porsi,
                 andika_prioritas):
        self.nomor = andika_nomor
        self.pelanggan = andika_pelanggan
        self.detail = andika_detail
        self.total = andika_total
        self.porsi = andika_porsi
        self.prioritas = andika_prioritas
        self.next = None


class AndikaPriorityQueue:
    def __init__(self):
        self.head = None
        self.tail = None

    def andika_enqueue(self, andika_node):
        # Pesanan >= 4 porsi masuk ke depan.
        if self.head is None:
            self.head = andika_node
            self.tail = andika_node
            return

        if andika_node.prioritas:
            if not self.head.prioritas:
                andika_node.next = self.head
                self.head = andika_node
                return

            # Sisipkan setelah kelompok prioritas yang sudah ada.
            bantu = self.head
            while bantu.next is not None and bantu.next.prioritas:
                bantu = bantu.next

            andika_node.next = bantu.next
            bantu.next = andika_node

            if andika_node.next is None:
                self.tail = andika_node
        else:
            self.tail.next = andika_node
            self.tail = andika_node

    def andika_dequeue(self):
        if self.head is None:
            return None

        node_diambil = self.head
        self.head = self.head.next

        if self.head is None:
            self.tail = None

        node_diambil.next = None
        return node_diambil

    def andika_peek(self):
        return self.head

    def andika_tampilkan_antrean(self):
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


class AndikaReceiptNode:
    def __init__(self, andika_nomor, andika_pelanggan,
                 andika_detail, andika_total, andika_porsi):
        self.nomor = andika_nomor
        self.pelanggan = andika_pelanggan
        self.detail = andika_detail
        self.total = andika_total
        self.porsi = andika_porsi
        self.prev = None
        self.next = None


class AndikaReceiptHistory:
    def __init__(self):
        self.head = None
        self.tail = None

    def andika_tambah_struk(self, andika_node):
        if self.head is None:
            self.head = andika_node
            self.tail = andika_node
        else:
            andika_node.prev = self.tail
            self.tail.next = andika_node
            self.tail = andika_node

    def andika_tampilkan_maju(self):
        print("\n========== RIWAYAT STRUK (MAJU) ==========")
        bantu = self.head

        if bantu is None:
            print("Belum ada riwayat struk.")
            return

        while bantu is not None:
            print("Struk #{} | {} | Rp{:,}".format(
                bantu.nomor, bantu.pelanggan, bantu.total
            ))
            bantu = bantu.next

    def andika_tampilkan_mundur(self):
        print("\n========== RIWAYAT STRUK (MUNDUR) ==========")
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

class NurSalesNode:
    def __init__(self, nur_nomor, nur_pelanggan, nur_total, nur_porsi):
        self.nomor = nur_nomor
        self.pelanggan = nur_pelanggan
        self.total = nur_total
        self.porsi = nur_porsi
        self.next = None


class NurSalesList:
    def __init__(self):
        self.head = None
        self.tail = None

    def nur_tambah_transaksi(self, nur_nomor, nur_pelanggan,
                             nur_total, nur_porsi):
        node_baru = NurSalesNode(
            nur_nomor, nur_pelanggan, nur_total, nur_porsi
        )

        if self.head is None:
            self.head = node_baru
            self.tail = node_baru
        else:
            self.tail.next = node_baru
            self.tail = node_baru


class NurBubbleSort:
    def nur_urut_menu_termurah(self, nur_menu):
        # Bubble Sort manual: harga terkecil ke terbesar.
        if nur_menu.head is None:
            return

        berubah = True
        while berubah:
            berubah = False
            sekarang = nur_menu.head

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

    def nur_urut_omzet_terbesar(self, nur_transaksi):
        # Bubble Sort manual: omzet terbesar ke terkecil.
        if nur_transaksi.head is None:
            return

        berubah = True
        while berubah:
            berubah = False
            sekarang = nur_transaksi.head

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

    def nur_tampilkan_laporan(self, nur_transaksi):
        print("\n========== LAPORAN OMZET TERBESAR ==========")
        bantu = nur_transaksi.head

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

    def nur_simpan_file(self, nur_transaksi, nur_total_omzet,
                        nur_jumlah_transaksi):
        # File I/O menggunakan open bawaan Python, tanpa import.
        file_laporan = open(
            "laporan_warkop_walikota.txt", "w", encoding="utf-8"
        )

        file_laporan.write("============================================\n")
        file_laporan.write("       LAPORAN WARKOP WALIKOTA\n")
        file_laporan.write("============================================\n")
        file_laporan.write("Jumlah transaksi : {}\n".format(
            nur_jumlah_transaksi
        ))
        file_laporan.write("Total omzet      : Rp{:,}\n\n".format(
            nur_total_omzet
        ))
        file_laporan.write("URUTAN OMZET TERBESAR\n")
        file_laporan.write("--------------------------------------------\n")

        bantu = nur_transaksi.head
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

        file_laporan.write("--------------------------------------------\n")
        file_laporan.write("Laporan dibuat melalui program Warkop Walikota.\n")
        file_laporan.close()
        print("\nLaporan berhasil disimpan ke laporan_warkop_walikota.txt")


# =========================
# PROGRAM UTAMA / INTEGRASI
# =========================

class RidwanWarkopApp:
    def __init__(self):
        self.menu = RidwanMenuLinkedList()
        self.stack_undo = NazilaStack()
        self.antrean = AndikaPriorityQueue()
        self.riwayat = AndikaReceiptHistory()
        self.transaksi = NurSalesList()
        self.sorting = NurBubbleSort()
        self.nomor_pesanan = 1
        self.total_omzet = 0
        self.jumlah_transaksi = 0

        self.ridwan_inisialisasi_menu()

    def ridwan_inisialisasi_menu(self):
        self.menu.ridwan_tambah_menu(
            104, "Kopi Susu Gula Aren", "Minuman", 15000, 10
        )
        self.menu.ridwan_tambah_menu(
            102, "Es Teh Tarik", "Minuman", 12000, 8
        )
        self.menu.ridwan_tambah_menu(
            107, "Pisang Epe Cokelat Keju", "Makanan", 18000, 5
        )
        self.menu.ridwan_tambah_menu(
            101, "Jalangkote (isi 3)", "Makanan", 10000, 12
        )

    def ridwan_tambah_pesanan(self):
        keranjang = NazilaCart()

        while True:
            self.menu.ridwan_tampilkan_menu()
            print("Ketik 0 pada kode menu untuk selesai memilih.")
            kode_input = input("Masukkan kode menu: ").strip()

            if kode_input == "0":
                break

            if not kode_input.isdigit():
                print("Kode harus berupa angka.")
                continue

            kode = int(kode_input)
            menu_dipilih = self.menu.ridwan_cari_menu(kode)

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

            berhasil, pesan = self.menu.ridwan_kurangi_stok(kode, jumlah)
            if berhasil:
                keranjang.nazila_tambah_item(
                    menu_dipilih if menu_dipilih is not None else
                    RidwanMenuNode(kode_menu, nama_menu, kategori_menu,
                                   harga_menu, 0),
                    jumlah, self.stack_undo
                )
                print(pesan)
                if self.menu.ridwan_cari_menu(kode) is None:
                    print("Stok menu habis: node otomatis dihapus dari Linked List.")
            else:
                print(pesan)

            keranjang.nazila_tampilkan_keranjang()

            pilihan = input("Undo item terakhir? (y/t): ").strip().lower()
            if pilihan == "y":
                self.ridwan_undo_item(keranjang)

        if keranjang.head is None:
            print("Tidak ada pesanan yang disimpan.")
            return

        keranjang.nazila_tampilkan_keranjang()
        konfirmasi = input("Konfirmasi pembayaran? (y/t): ").strip().lower()

        if konfirmasi != "y":
            print("Pesanan dibatalkan. Mengembalikan stok...")
            while not self.stack_undo.nazila_kosong():
                aksi = self.stack_undo.nazila_pop()
                self.menu.ridwan_pulihkan_menu(
                    aksi.kode, aksi.nama, aksi.kategori,
                    aksi.harga, aksi.jumlah
                )
            keranjang.nazila_kosongkan()
            return

        pelanggan = input("Nama pelanggan: ").strip()
        if pelanggan == "":
            pelanggan = "Pelanggan Umum"

        self.ridwan_proses_checkout(keranjang, pelanggan)

    def ridwan_undo_item(self, keranjang):
        aksi = self.stack_undo.nazila_pop()

        if aksi is None:
            print("Tidak ada item yang dapat di-Undo.")
            return

        item_dihapus = keranjang.nazila_hapus_item_terakhir()

        if item_dihapus is not None:
            self.menu.ridwan_pulihkan_menu(
                aksi.kode, aksi.nama, aksi.kategori,
                aksi.harga, aksi.jumlah
            )
            print("Undo berhasil: {} x {} dikembalikan.".format(
                aksi.nama, aksi.jumlah
            ))

    def ridwan_buat_detail_struk(self, keranjang):
        detail = ""
        bantu = keranjang.head

        while bantu is not None:
            detail += "{} x {} = Rp{:,}; ".format(
                bantu.nama, bantu.jumlah, bantu.subtotal
            )
            bantu = bantu.next

        return detail

    def ridwan_proses_checkout(self, keranjang, pelanggan):
        nomor = self.nomor_pesanan
        detail = self.ridwan_buat_detail_struk(keranjang)
        total = keranjang.total
        porsi = keranjang.total_porsi
        prioritas = porsi >= 4

        node_antrean = AndikaOrderNode(
            nomor, pelanggan, detail, total, porsi, prioritas
        )
        self.antrean.andika_enqueue(node_antrean)

        node_struk = AndikaReceiptNode(
            nomor, pelanggan, detail, total, porsi
        )
        self.riwayat.andika_tambah_struk(node_struk)

        self.transaksi.nur_tambah_transaksi(
            nomor, pelanggan, total, porsi
        )

        self.total_omzet += total
        self.jumlah_transaksi += 1

        print("\n=============== STRUK PEMBAYARAN ===============")
        print("Nomor pesanan :", nomor)
        print("Pelanggan     :", pelanggan)
        print("Detail        :", detail)
        print("Total porsi   :", porsi)
        print("Total bayar   : Rp{:,}".format(total))
        print("Status antrean:", "PRIORITAS" if prioritas else "NORMAL")
        print("=================================================")

        if prioritas:
            print("Pesanan minimal 4 porsi: masuk antrean paling depan.")
        else:
            print("Pesanan masuk antrean normal.")

        self.nomor_pesanan += 1
        keranjang.nazila_kosongkan()
        self.stack_undo.nazila_bersihkan()

    def ridwan_proses_antrean_dapur(self):
        self.antrean.andika_tampilkan_antrean()
        pilihan = input("\nProses pesanan berikutnya? (y/t): ").strip().lower()

        if pilihan == "y":
            pesanan = self.antrean.andika_dequeue()
            if pesanan is None:
                print("Tidak ada pesanan di antrean.")
            else:
                print("\nPesanan #{} milik {} sedang diproses.".format(
                    pesanan.nomor, pesanan.pelanggan
                ))
                print("Detail:", pesanan.detail)
                print("Pesanan selesai diproses.")

    def ridwan_tampilkan_riwayat(self):
        print("\n1. Lihat riwayat dari awal ke akhir")
        print("2. Lihat riwayat dari akhir ke awal")
        pilihan = input("Pilih: ").strip()

        if pilihan == "1":
            self.riwayat.andika_tampilkan_maju()
        elif pilihan == "2":
            self.riwayat.andika_tampilkan_mundur()
        else:
            print("Pilihan tidak valid.")

    def ridwan_tutup_kasir(self):
        print("\n========== TUTUP KASIR ==========")
        print("Jumlah transaksi : {}".format(self.jumlah_transaksi))
        print("Total omzet      : Rp{:,}".format(self.total_omzet))

        # Bubble Sort menu termurah ke termahal.
        self.sorting.nur_urut_menu_termurah(self.menu)
        print("\nKatalog setelah Bubble Sort (harga termurah):")
        self.menu.ridwan_tampilkan_menu()

        # Bubble Sort transaksi omzet terbesar ke terkecil.
        self.sorting.nur_urut_omzet_terbesar(self.transaksi)
        self.sorting.nur_tampilkan_laporan(self.transaksi)

        self.sorting.nur_simpan_file(
            self.transaksi, self.total_omzet, self.jumlah_transaksi
        )

    def ridwan_menu_utama(self):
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
                self.menu.ridwan_tampilkan_menu()
            elif pilihan == "2":
                self.ridwan_tambah_pesanan()
            elif pilihan == "3":
                self.antrean.andika_tampilkan_antrean()
            elif pilihan == "4":
                self.ridwan_proses_antrean_dapur()
            elif pilihan == "5":
                self.ridwan_tampilkan_riwayat()
            elif pilihan == "6":
                self.ridwan_tutup_kasir()
            elif pilihan == "0":
                print("Terima kasih telah menggunakan Warkop Walikota.")
                break
            else:
                print("Pilihan tidak tersedia. Silakan coba lagi.")


# Menjalankan aplikasi.
# Tidak memerlukan import atau fungsi main tambahan.
aplikasi_warkop = RidwanWarkopApp()
aplikasi_warkop.ridwan_menu_utama()
