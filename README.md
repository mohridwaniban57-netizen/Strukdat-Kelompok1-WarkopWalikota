# STRUKDAT-KELOMPOK1-WARKOPWALIKOTA

## Proyek Akhir Mata Kuliah Struktur Data (Python)

Aplikasi kasir dan manajemen antrean dapur berbasis terminal (CLI) untuk Warkop Walikota.

## Anggota dan pembagian tugas

| Anggota | Tanggung jawab |
|---|---|
| Moh. Ridwan | Modul 1: Singly Linked List katalog menu, pencarian, pengurangan stok, dan hapus_menu_habis() |
| Nazila Fadliyah | Modul 3A: Stack manual untuk fitur Undo item terakhir |
| Andika Heru Prasetyo | Modul 2: Priority Queue antrean dapur; Modul 3B: Doubly Linked List riwayat struk |
| Nur Filani | Modul 4: Bubble Sort menu termurah, Bubble Sort omzet terbesar, dan File I/O |

## Varian wajib Kelompok 1

1. Singly Linked List dan method `hapus_menu_habis()` untuk menghapus node ketika stok mencapai nol.
2. Priority Enqueue: pesanan dengan total minimal 4 porsi masuk ke bagian paling depan antrean.
3. Bubble Sort: menu diurutkan dari harga termurah dan transaksi diurutkan berdasarkan omzet terbesar.

## Cara menjalankan

1. Pastikan Python 3 sudah terpasang.
2. Simpan file program dengan nama `warkop_walikota_kelompok1.py`.
3. Buka terminal pada folder tempat file disimpan.
4. Jalankan:

   `python warkop_walikota_kelompok1.py`

5. Ikuti pilihan menu yang tampil di terminal.
6. Pilih `6. Tutup kasir dan buat laporan` untuk menghasilkan `laporan_warkop_walikota.txt`.

## Struktur data yang diterapkan

- Singly Linked List: node menu dengan pointer `next`.
- Stack: pointer `top`, operasi `push` dan `pop` untuk Undo.
- Priority Queue: pointer `head` dan `tail`, operasi enqueue/dequeue/peek.
- Doubly Linked List: pointer `prev` dan `next` untuk riwayat struk.
- Bubble Sort: pengurutan manual tanpa `sort()` atau `sorted()`.

## Catatan

Program ini dibuat tanpa baris `import`, dictionary, set, `collections.deque`, `queue.Queue`, `list.pop(0)`, `sort()`, atau `sorted()`. Seluruh struktur data inti dibuat manual menggunakan class dan Node.
