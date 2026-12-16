# ==============================================================================
# PROYEK UAS: PROGRAM MANAJEMEN KONTAK
# Mata Kuliah : Dasar Pemrograman (Semester Ganjil 2026/2027)
# Kelas       : 1A SI — Kelompok 4
# Anggota     : 1. Randi Andriansyah Ramadhan (26083000015) - Ketua
#               2. Faris Hanif Pratama        (26083000020)
#               3. Emilia Kahilyatul Carissima(26083000012)
#               4. Ailen Anindya Marzeliyanti (26083000008)
# ==============================================================================
# Prompt AI (hanya untuk cross-check / review kode yang sudah kami buat):
# "Tolong cek kode Manajemen Kontak yang sudah kami buat: apakah pengecekan
# nama ganda yang berbeda huruf besar/kecil, validasi nomor HP, dan try/except
# saat membaca kontak.txt sudah aman dan tidak rawan KeyError?"
# ==============================================================================

NAMA_FILE = "kontak.txt"

# --- Bagian Faris Hanif Pratama (26083000020): Pembersihan Teks & File ---



# --- Bagian Emilia Kahilyatul Carissima (26083000012): Validasi, Tambah & Ubah ---



# --- Bagian Ailen Anindya Marzeliyanti (26083000008): Cari, Hapus & Kelompokkan ---



# --- Bagian Randi Andriansyah Ramadhan (26083000015): Tampilan & Menu Utama ---

def tampilkan_semua(data):
    """Menampilkan seluruh daftar kontak yang tersimpan."""
    if not data:
        print("Daftar kontak masih kosong.")
        return
    print(f"\n--- Daftar Kontak ({len(data)} orang) ---")
    for i, info in enumerate(data.values(), start=1):
        print(f"{i}. {info['nama']} | {info['hp']} | [{info['kategori']}]")


def input_aman(prompt):
    """Membaca input pengguna dengan aman agar tidak crash saat EOF/Ctrl+C."""
    try:
        return input(prompt)
    except (EOFError, KeyboardInterrupt):
        print("\nInput dihentikan.")
        return ""


def main():
    """Fungsi utama untuk menjalankan menu interaktif Manajemen Kontak."""
    data_kontak = muat_kontak(NAMA_FILE)
    print("========================================")
    print("   APLIKASI MANAJEMEN KONTAK (KEL. 4)   ")
    print("========================================")

    while True:
        print("\nMenu Utama:")
        print("1. Tampilkan Semua Kontak")
        print("2. Tambah Kontak")
        print("3. Cari Kontak")
        print("4. Ubah Kontak")
        print("5. Hapus Kontak")
        print("6. Kelompokkan Kontak per Kategori")
        print("7. Keluar")

        pilihan = bersihkan_teks(input_aman("Pilih menu (1-7): "))

        if pilihan == "1":
            tampilkan_semua(data_kontak)

        elif pilihan == "2":
            nama = input_aman("Nama lengkap : ")
            hp = input_aman("Nomor HP     : ")
            kategori = input_aman("Kategori (Keluarga/Kampus/Kerja/Umum): ")
            berhasil, pesan = tambah_kontak(data_kontak, nama, hp, kategori)
            print(pesan)
            if berhasil:
                simpan_kontak(data_kontak, NAMA_FILE)

        elif pilihan == "3":
            kata = input_aman("Masukkan nama yang dicari: ")
            hasil = cari_kontak(data_kontak, kata)
            if not hasil:
                print(f"Kontak '{bersihkan_teks(kata)}' tidak ditemukan.")
            else:
                print(f"\nDitemukan {len(hasil)} kontak:")
                for info in hasil:
                    print(f"- {info['nama']} | {info['hp']} | [{info['kategori']}]")

        elif pilihan == "4":
            nama = input_aman("Nama kontak yang ingin diubah: ")
            if bersihkan_teks(nama).lower() not in data_kontak:
                print(f"Kontak '{bersihkan_teks(nama)}' tidak ditemukan.")
            else:
                print("Kosongkan jika tidak ingin mengubah field tersebut.")
                hp_baru = input_aman("Nomor HP baru      : ")
                kat_baru = input_aman("Kategori baru      : ")
                berhasil, pesan = ubah_kontak(data_kontak, nama, hp_baru, kat_baru)
                print(pesan)
                if berhasil:
                    simpan_kontak(data_kontak, NAMA_FILE)

        elif pilihan == "5":
            nama = input_aman("Nama kontak yang ingin dihapus: ")
            berhasil, pesan = hapus_kontak(data_kontak, nama)
            print(pesan)
            if berhasil:
                simpan_kontak(data_kontak, NAMA_FILE)

        elif pilihan == "6":
            if not data_kontak:
                print("Daftar kontak masih kosong.")
            else:
                grup = kelompokkan_kontak(data_kontak)
                print(f"\n--- Pengelompokan Kontak ({len(grup)} kategori) ---")
                for kat in sorted(grup.keys()):
                    daftar = grup[kat]
                    print(f"\n[{kat}] ({len(daftar)} kontak):")
                    for info in daftar:
                        print(f"  - {info['nama']} ({info['hp']})")

        elif pilihan == "7":
            simpan_kontak(data_kontak, NAMA_FILE)
            print("Data tersimpan. Terima kasih telah menggunakan Aplikasi Manajemen Kontak!")
            break

        else:
            print("Pilihan tidak valid. Silakan masukkan angka 1 sampai 7.")


if __name__ == "__main__":
    main()