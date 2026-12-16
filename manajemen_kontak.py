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

def bersihkan_teks(teks):
    """Membersihkan spasi berlebih pada teks."""
    return " ".join(teks.strip().split())


def muat_kontak(nama_file=NAMA_FILE):
    """Membaca data kontak dari file teks ke dalam dictionary.
    Mengembalikan dictionary {nama_kunci: {'nama': str, 'hp': str, 'kategori': str}}."""
    data = {}
    try:
        with open(nama_file, "r", encoding="utf-8") as f:
            for nomor_baris, baris in enumerate(f, start=1):
                baris = baris.strip()
                if not baris:
                    continue
                bagian = baris.split("|")
                if len(bagian) != 3:
                    print(f"[Peringatan] Baris {nomor_baris} di {nama_file} dilewati (format tidak sesuai).")
                    continue
                nama = bersihkan_teks(bagian[0])
                hp = bersihkan_teks(bagian[1])
                kategori = bersihkan_teks(bagian[2]).title()
                if nama:
                    data[nama.lower()] = {
                        "nama": nama,
                        "hp": hp,
                        "kategori": kategori if kategori else "Umum",
                    }
    except FileNotFoundError:
        print(f"[Info] File '{nama_file}' belum ada. Memulai dengan daftar kontak kosong.")
    except OSError as err:
        print(f"[Error] Gagal membaca file '{nama_file}': {err}")
    return data


def simpan_kontak(data, nama_file=NAMA_FILE):
    """Menyimpan seluruh data dictionary kontak ke file teks.
    Mengembalikan True jika berhasil, False jika terjadi error file."""
    try:
        with open(nama_file, "w", encoding="utf-8") as f:
            for info in data.values():
                f.write(f"{info['nama']}|{info['hp']}|{info['kategori']}\n")
        return True
    except OSError as err:
        print(f"[Error] Gagal menyimpan ke file '{nama_file}': {err}")
        return False

# --- Bagian Emilia Kahilyatul Carissima (26083000012): Validasi, Tambah & Ubah ---

def validasi_nomor_hp(nomor):
    """Memeriksa dan menormalisasi nomor HP.
    Mengembalikan tuple (valid: bool, hasil_atau_pesan: str).
    Nomor valid jika hanya berisi angka (boleh diawali '+') dengan panjang 10-15 digit."""
    bersih = nomor.strip().replace(" ", "").replace("-", "")
    if not bersih:
        return False, "Nomor HP tidak boleh kosong."

    angka_saja = bersih[1:] if bersih.startswith("+") else bersih
    if not angka_saja.isdigit():
        return False, "Nomor HP hanya boleh berisi angka (boleh diawali '+')."

    if len(angka_saja) < 10 or len(angka_saja) > 15:
        return False, "Panjang nomor HP harus antara 10 sampai 15 digit."

    return True, bersih


def tambah_kontak(data, nama_input, hp_input, kategori_input):
    """Menambahkan kontak baru ke dictionary jika nama belum ada dan nomor HP valid.
    Mengembalikan tuple (berhasil: bool, pesan: str)."""
    nama = bersihkan_teks(nama_input).title()
    if not nama:
        return False, "Nama kontak tidak boleh kosong."

    kunci = nama.lower()
    if kunci in data:
        return False, f"Kontak dengan nama '{data[kunci]['nama']}' sudah terdaftar (nama ganda)."

    valid, hasil_hp = validasi_nomor_hp(hp_input)
    if not valid:
        return False, hasil_hp

    kategori = bersihkan_teks(kategori_input).title()
    if not kategori:
        kategori = "Umum"

    data[kunci] = {
        "nama": nama,
        "hp": hasil_hp,
        "kategori": kategori,
    }
    return True, f"Kontak '{nama}' ({hasil_hp} - {kategori}) berhasil ditambahkan."


def ubah_kontak(data, nama_target, hp_baru="", kategori_baru=""):
    """Mengubah nomor HP dan/atau kategori kontak yang sudah ada.
    Mengembalikan tuple (berhasil: bool, pesan: str)."""
    kunci = bersihkan_teks(nama_target).lower()
    if kunci not in data:
        return False, f"Kontak '{bersihkan_teks(nama_target)}' tidak ditemukan."

    kontak_lama = data[kunci]
    hp_final = kontak_lama["hp"]
    kategori_final = kontak_lama["kategori"]

    if bersihkan_teks(hp_baru):
        valid, hasil_hp = validasi_nomor_hp(hp_baru)
        if not valid:
            return False, hasil_hp
        hp_final = hasil_hp

    if bersihkan_teks(kategori_baru):
        kategori_final = bersihkan_teks(kategori_baru).title()

    data[kunci]["hp"] = hp_final
    data[kunci]["kategori"] = kategori_final
    return True, f"Kontak '{kontak_lama['nama']}' berhasil diperbarui."

# --- Bagian Ailen Anindya Marzeliyanti (26083000008): Cari, Hapus & Kelompokkan ---

def cari_kontak(data, kata_kunci):
    """Mencari kontak berdasarkan potongan nama (tidak membedakan huruf besar/kecil).
    Mengembalikan list berisi dictionary kontak yang cocok."""
    kunci = bersihkan_teks(kata_kunci).lower()
    if not kunci:
        return []
    hasil = []
    for info in data.values():
        if kunci in info["nama"].lower():
            hasil.append(info)
    return hasil


def hapus_kontak(data, nama_target):
    """Menghapus kontak dari dictionary berdasarkan nama.
    Mengembalikan tuple (berhasil: bool, pesan: str)."""
    kunci = bersihkan_teks(nama_target).lower()
    if kunci not in data:
        return False, f"Kontak '{bersihkan_teks(nama_target)}' tidak ditemukan."

    terhapus = data.pop(kunci)
    return True, f"Kontak '{terhapus['nama']}' berhasil dihapus."


def kelompokkan_kontak(data):
    """Mengelompokkan kontak berdasarkan kategori.
    Mengembalikan dictionary {kategori: [daftar_kontak]}."""
    grup = {}
    for info in data.values():
        kat = info["kategori"]
        if kat not in grup:
            grup[kat] = []
        grup[kat].append(info)
    return grup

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