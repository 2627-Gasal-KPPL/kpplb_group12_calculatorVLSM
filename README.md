# VLSMCLI

**IPv4 Subnetting Toolkit — Calculate. Allocate. Understand.**

VLSMCLI adalah aplikasi *command-line interface* (CLI) berbasis Python untuk membantu pengguna melakukan perhitungan subnet IPv4 dan membagi satu jaringan menjadi beberapa subnet menggunakan metode **Variable Length Subnet Mask (VLSM)**.

Aplikasi ini dikembangkan sebagai Final Project KPPL. Pengguna berinteraksi melalui terminal dengan memilih menu dan memasukkan alamat IPv4, prefix CIDR, atau kebutuhan jumlah host.

## Fitur Utama

VLSMCLI menyediakan empat fitur utama yang sesuai dengan requirement proyek:

| Menu | ID | Fitur | Deskripsi |
|:---:|:---:|---|---|
| `1` | R1 | **Subnet Calculator** | Menghitung network address, subnet mask, broadcast address, rentang IP yang dapat digunakan, total alamat, dan jumlah *usable hosts*. |
| `2` | R2 | **Host Requirement** | Menentukan prefix CIDR terkecil yang dapat menampung jumlah *usable hosts* yang diminta. |
| `3` | R3 | **VLSM Allocator** | Membagi *parent network* menjadi beberapa subnet yang tidak saling tumpang tindih berdasarkan kebutuhan host. Alokasi dilakukan dari kebutuhan terbesar ke terkecil. |
| `4` | R4 | **IP Membership Checker** | Memeriksa apakah suatu alamat IPv4 termasuk ke dalam blok subnet tertentu. |
| `0` | — | **Exit** | Menutup aplikasi. |

### Fitur Tambahan

- **Binary Breakdown** — menampilkan representasi biner alamat IPv4, subnet mask, dan network address. Bit jaringan dan bit host dibedakan dengan warna.
- **Allocation Bar** — memberikan gambaran proporsi alamat yang telah dialokasikan dan alamat yang masih tersedia pada proses VLSM.
- **VLSM Split Tree** — menampilkan proses pembagian blok CIDR, termasuk subnet yang dialokasikan dan blok yang masih tersedia.
- **Input Validation** — memeriksa input pengguna dan menampilkan pesan kesalahan yang mudah dipahami agar input yang tidak valid tidak menyebabkan aplikasi berhenti secara tiba-tiba.

## Persyaratan Sistem

Sebelum menjalankan aplikasi, pastikan perangkat memiliki:

- **Python 3.10 atau lebih baru.** Proyek telah diuji pada lingkungan Windows dengan Python 3.13 dan Python 3.14.
- **Python Launcher (`py`)** pada Windows jika ingin menggunakan `setup.bat`.
- **Git**, jika ingin mengambil proyek menggunakan perintah `git clone`.
- Terminal atau Command Prompt. File `.bat` disediakan untuk Windows.
- Koneksi internet saat pertama kali memasang dependency dari `requirements.txt`.

### Dependency

Dependency pihak ketiga yang digunakan tercantum dalam `requirements.txt`:

| Package | Kegunaan |
|---|---|
| `rich>=13.0` | Membantu menampilkan antarmuka terminal berupa teks berwarna, panel, tabel, prompt, dan visualisasi. |

Modul `ipaddress` dan `collections.abc` yang digunakan aplikasi merupakan bagian dari *Python Standard Library*, sehingga tidak perlu dipasang secara terpisah.

## Cara Instalasi dan Menjalankan Aplikasi

Pastikan semua perintah dijalankan dari **folder utama proyek** (folder yang berisi `README.md`, `requirements.txt`, `setup.bat`, dan `run.bat`).

### 1. Mengambil proyek dari GitHub

Clone repository, kemudian masuk ke folder proyek:

```bash
git clone https://github.com/2627-Gasal-KPPL/kpplb_group12_calculatorVLSM.git
cd kpplb_group12_calculatorVLSM
```

Jika proyek diunduh dalam bentuk ZIP, ekstrak file tersebut terlebih dahulu. Setelah itu, buka terminal pada folder hasil ekstraksi yang berisi `README.md`.

### 2. Menjalankan di Windows (cara yang direkomendasikan)

Proyek menyediakan `setup.bat` dan `run.bat` agar pengguna tidak perlu mengetik seluruh perintah instalasi dan menjalankan aplikasi secara manual.

**Langkah A — Jalankan `setup.bat` satu kali saat persiapan awal**

- **PowerShell:**

  ```powershell
  .\setup.bat
  ```

- **Command Prompt (CMD):**

  ```bat
  setup.bat
  ```

`setup.bat` akan:

1. Mengarahkan proses ke folder proyek tempat file batch berada.
2. Membuat virtual environment bernama `.venv` jika belum tersedia.
3. Memasang dependency dari `requirements.txt` menggunakan Python di dalam `.venv`.
4. Menampilkan pesan keberhasilan atau kegagalan proses setup.

Jika setup berhasil, script menampilkan:

```text
Setup completed successfully!
You can now run run.bat
```

**Langkah B — Jalankan aplikasi menggunakan `run.bat`**

- **PowerShell:**

  ```powershell
  .\run.bat
  ```

- **Command Prompt (CMD):**

  ```bat
  run.bat
  ```

`run.bat` menjalankan `src\main.py` menggunakan interpreter Python yang berada di `.venv`. Jika `.venv` belum tersedia, jalankan `setup.bat` terlebih dahulu.

> **Catatan:** Virtual environment tidak perlu diaktifkan secara manual ketika menggunakan kedua file batch tersebut. Jalankan `setup.bat` saat pertama kali menyiapkan proyek atau ketika dependency perlu dipasang kembali. Untuk penggunaan berikutnya, cukup jalankan `run.bat`.

### 3. Menjalankan secara manual di Windows

Jika ingin menjalankan aplikasi tanpa file batch, buka PowerShell pada folder utama proyek dan jalankan:

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe src\main.py
```

Perintah tersebut membuat virtual environment, memasang dependency, lalu menjalankan aplikasi.

### 4. Menjalankan di macOS atau Linux

File `.bat` ditujukan untuk Windows. Pada macOS atau Linux, jalankan perintah berikut dari folder utama proyek:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python src/main.py
```

## Cara Menggunakan Aplikasi

Setelah aplikasi dijalankan, VLSMCLI menampilkan banner dan **MAIN MENU**. Masukkan angka `1` sampai `4` untuk memilih fitur, atau `0` untuk keluar.

| Pilihan | Fitur | Input yang diminta | Contoh |
|:---:|---|---|---|
| `1` | Subnet Calculator | Alamat IPv4 dengan prefix CIDR | `192.168.1.37/26` |
| `2` | Host Requirement | Jumlah *usable hosts* | `50` |
| `3` | VLSM Allocator | *Parent network* dan daftar kebutuhan host dipisahkan koma | `192.168.10.0/24` dan `100, 50, 20, 10` |
| `4` | IP Membership Checker | Alamat IPv4 dan subnet CIDR | `192.168.1.70` dan `192.168.1.0/26` |
| `0` | Exit | Tidak memerlukan input tambahan | — |

Setelah suatu perhitungan selesai atau input ditolak, aplikasi kembali ke menu utama. Pilih `0` untuk menutup aplikasi.

## Contoh Penggunaan

Contoh berikut menggunakan input dan hasil perhitungan yang sesuai dengan fungsi aplikasi.

### 1. Subnet Calculator (R1)

Pilih menu `1`, kemudian masukkan alamat IPv4 beserta prefix CIDR:

```text
Select an option [0-4]: 1
IPv4 address/CIDR (example: 192.168.1.10/26): 192.168.1.37/26
```

Hasil perhitungan:

| Field | Value |
|---|---|
| Input Address | `192.168.1.37/26` |
| Network | `192.168.1.0/26` |
| Subnet Mask | `255.255.255.192` |
| Broadcast | `192.168.1.63` |
| First Host | `192.168.1.1` |
| Last Host | `192.168.1.62` |
| Total Addresses | `64` |
| Usable Hosts | `62` |

Setelah hasil ditampilkan, aplikasi menanyakan apakah pengguna ingin melihat **Binary Breakdown**. Masukkan `y` atau `yes` untuk menampilkannya, atau `n` atau `no` untuk melewatinya. Menekan Enter akan memilih opsi default, yaitu No.

### 2. Host Requirement (R2)

Pilih menu `2`, kemudian masukkan jumlah host yang dibutuhkan:

```text
Select an option [0-4]: 2
Required usable hosts (example: 50): 50
```

Hasil utamanya:

| Field | Value |
|---|---|
| Required Hosts | `50` |
| CIDR Prefix | `/26` |
| Subnet Mask | `255.255.255.192` |
| Total Addresses | `64` |
| Usable Hosts | `62` |

Prefix `/26` dipilih karena menyediakan 62 *usable hosts*, sehingga dapat menampung kebutuhan 50 host.

### 3. VLSM Allocator (R3)

Pilih menu `3`, masukkan parent network, kemudian masukkan kebutuhan host yang dipisahkan dengan koma:

```text
Select an option [0-4]: 3
Parent network (example: 192.168.10.0/24): 192.168.10.0/24
Host requirements, comma-separated (example: 100, 50, 20, 10): 100, 50, 20, 10
```

Hasil alokasi:

| Required Hosts | Subnet | Subnet Mask | Usable Range | Broadcast |
|---:|---|---|---|---|
| `100` | `192.168.10.0/25` | `255.255.255.128` | `192.168.10.1 – 192.168.10.126` | `192.168.10.127` |
| `50` | `192.168.10.128/26` | `255.255.255.192` | `192.168.10.129 – 192.168.10.190` | `192.168.10.191` |
| `20` | `192.168.10.192/27` | `255.255.255.224` | `192.168.10.193 – 192.168.10.222` | `192.168.10.223` |
| `10` | `192.168.10.224/28` | `255.255.255.240` | `192.168.10.225 – 192.168.10.238` | `192.168.10.239` |

Kebutuhan host dialokasikan dari yang terbesar ke yang terkecil. Setiap subnet ditempatkan pada batas blok yang sesuai sehingga subnet tidak saling tumpang tindih. Aplikasi juga menampilkan ringkasan jumlah alamat yang dialokasikan, **Allocation Bar**, legenda, dan **VLSM Split Tree**.

### 4. IP Membership Checker (R4)

Pilih menu `4`, masukkan alamat IPv4 yang ingin diperiksa, lalu masukkan subnet CIDR:

```text
Select an option [0-4]: 4
IPv4 address (example: 192.168.1.40): 192.168.1.70
Subnet (example: 192.168.1.0/26): 192.168.1.0/26
```

Hasil pemeriksaan:

```text
IP Address : 192.168.1.70
Subnet     : 192.168.1.0/26
Result     : IP does not belong to this subnet.
```

Alamat `192.168.1.70` berada di luar blok `192.168.1.0/26`, sehingga hasil pemeriksaan menyatakan bahwa alamat tersebut tidak termasuk ke dalam subnet.

## Validasi Input dan Penanganan Kesalahan

Aplikasi memvalidasi input sebelum melakukan perhitungan. Jika input tidak sesuai, pesan kesalahan ditampilkan dan aplikasi kembali ke menu utama.

| Kondisi | Pesan yang ditampilkan |
|---|---|
| Input kosong | `Input cannot be empty` |
| Format subnet/CIDR tidak sesuai | `Invalid subnet. Use the format 192.168.1.0/24` |
| Alamat IPv4 tidak valid | `Invalid IPv4 address` |
| Prefix di luar `/1` sampai `/30` atau bukan angka | `Invalid prefix. Enter a number from 1 to 30` |
| Jumlah host bukan angka | `Please enter a number` |
| Jumlah host nol atau negatif | `Number of hosts must be at least 1` |
| Elemen daftar kebutuhan host tidak valid | `Host requirements must be positive numbers` |
| Kapasitas parent network tidak mencukupi | `Not enough address space in the parent network` |
| Kebutuhan host melebihi kapasitas maksimum | `Number of hosts is too large` |
| Pilihan menu tidak tersedia | `Invalid menu option. Please select 0 to 4` |

## Batasan Aplikasi

- Aplikasi hanya mendukung **IPv4**, bukan IPv6.
- Prefix CIDR yang didukung adalah **`/1` sampai `/30`**. Prefix `/31` dan `/32` berada di luar ruang lingkup aplikasi.
- Perhitungan *usable hosts* mengecualikan network address dan broadcast address.
- IP Membership Checker memeriksa apakah alamat berada di dalam blok subnet. Karena itu, network address dan broadcast address tetap dianggap sebagai bagian dari blok subnet, tetapi bukan sebagai *usable host*.
- Alokasi VLSM hanya berhasil jika seluruh kebutuhan host dapat ditampung di dalam parent network. Jika kapasitas tidak cukup, aplikasi menampilkan pesan kesalahan dan tidak memberikan hasil alokasi parsial.
- Aplikasi berfokus pada perhitungan melalui CLI. Riwayat perhitungan tidak disimpan ke database atau file.

## Struktur Repository

Struktur utama repository adalah sebagai berikut:

```text
FP_KPPL/
├── README.md
├── .gitignore
├── requirements.txt
├── setup.bat
├── run.bat
├── docs/
│   ├── 01_plan.md
│   ├── 02_requirements.md
│   ├── 03_use_case/
│   │   ├── use_case_diagram.png
│   │   └── use_cases.md
│   ├── 04_design.md
│   └── 05_testing.md
└── src/
    ├── main.py
    ├── ui.py
    ├── validators.py
    ├── subnet_calc.py
    ├── vlsm.py
    └── ip_checker.py
```

### Ringkasan Modul Program

| File | Tanggung jawab |
|---|---|
| `src/main.py` | Menampilkan menu utama dan menghubungkan alur input, proses, serta output untuk fitur R1–R4. |
| `src/ui.py` | Mengatur tampilan terminal menggunakan Rich, termasuk banner, menu, tabel hasil, prompt, Binary Breakdown, Allocation Bar, dan Split Tree. |
| `src/validators.py` | Memvalidasi dan memproses input alamat IPv4, CIDR, jumlah host, serta daftar kebutuhan host. |
| `src/subnet_calc.py` | Melakukan perhitungan subnet dan menentukan prefix terkecil berdasarkan kebutuhan host. |
| `src/vlsm.py` | Mengalokasikan subnet VLSM yang tidak saling tumpang tindih di dalam parent network. |
| `src/ip_checker.py` | Memeriksa apakah alamat IPv4 termasuk ke dalam subnet tertentu. |

Folder `.venv` dibuat secara lokal oleh `setup.bat` dan tidak perlu dimasukkan ke repository.

## Hasil Pengujian

Pengujian dilakukan terhadap perhitungan subnet, kebutuhan host, alokasi VLSM, IP membership, validasi input, antarmuka, dan integrasi fitur.

Berdasarkan dokumentasi [`docs/05_testing.md`](docs/05_testing.md):

- **T01–T45:** 45 test case fungsional, UI, sistem, dan integrasi — **45 Pass, 0 Fail** pada Run 1.
- **AV1:** Pass — verifikasi clean clone, nama modul `src/vlsm.py`, import modul, serta startup dan exit aplikasi.
- **AV2:** Pass — instalasi dependency dari `requirements.txt` pada virtual environment baru dan verifikasi aplikasi dapat dijalankan.

AV1 dan AV2 merupakan verifikasi tambahan untuk repository dan instalasi, sehingga dilaporkan terpisah dan tidak dihitung ke dalam 45 test case T01–T45. Detail input, expected result, actual result, dan hasil pengujian tersedia pada dokumen testing.

## Anggota Kelompok

| Nama | NRP |
|---|---|
| Irsyad Akbar | 5025251243 |
| Matthew Adrian Putra | 5025251252 |

---

**VLSMCLI — IPv4 Subnetting Toolkit**  
*Calculate. Allocate. Understand.*
