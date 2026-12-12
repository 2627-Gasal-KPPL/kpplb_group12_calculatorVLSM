# VLSMCLI

Kalkulator subnet IPv4 dan VLSM (Variable Length Subnet Mask) untuk terminal. Aplikasi ini membantu mahasiswa dan pemula jaringan menghitung subnet dan membagi ruang alamat IPv4 tanpa hitung manual.

## Anggota
- Irsyad Akbar (NRP: 5025251243)
- Matthew Adrian Putra (NRP: 5025251252)

## Fitur
| Menu | Fitur | Fungsi |
|------|-------|--------|
| 1 | Subnet Calculator | Menghitung network address, subnet mask, broadcast address, rentang IP yang bisa dipakai, dan jumlah host dari alamat IPv4 dan prefix |
| 2 | Host Requirement Calculator | Mencari subnet terkecil yang cukup untuk sejumlah host |
| 3 | VLSM Calculator | Membagi parent network menjadi subnet tanpa tumpang tindih sesuai kebutuhan host masing-masing, dimulai dari kebutuhan terbesar |
| 4 | IP Membership Checker | Memeriksa apakah sebuah alamat IP termasuk dalam subnet tertentu |

Aplikasi hanya mendukung IPv4 dengan prefix /1 sampai /30. Input yang salah menampilkan pesan, tidak membuat aplikasi berhenti.

## Cara Menjalankan
Membutuhkan Python 3.10 atau lebih baru. Tidak perlu menginstal paket tambahan.
```
python src/vlsmcli.py
```
Pilih menu dengan mengetik angka lalu Enter. Ketik `0` untuk keluar.

## Contoh
Menu 1, Subnet Calculator:
```
Choose (0-4): 1
IPv4 address and prefix (example 192.168.1.10/26): 192.168.1.10/26
Network address   : 192.168.1.0
Subnet mask       : 255.255.255.192 (/26)
Broadcast address : 192.168.1.63
First usable IP   : 192.168.1.1
Last usable IP    : 192.168.1.62
Usable hosts      : 62
```

Menu 3, VLSM Calculator:
```
Choose (0-4): 3
Parent network (example 192.168.10.0/24): 192.168.10.0/24
Host requirements separated by commas (example 100, 50, 20, 10): 100, 50, 20, 10

Required  Subnet             Mask             Usable range                     Broadcast
100       192.168.10.0/25    255.255.255.128  192.168.10.1 - 192.168.10.126    192.168.10.127
50        192.168.10.128/26  255.255.255.192  192.168.10.129 - 192.168.10.190  192.168.10.191
20        192.168.10.192/27  255.255.255.224  192.168.10.193 - 192.168.10.222  192.168.10.223
10        192.168.10.224/28  255.255.255.240  192.168.10.225 - 192.168.10.238  192.168.10.239
```

Menu 4, IP Membership Checker:
```
Choose (0-4): 4
IPv4 address (example 192.168.1.40): 192.168.1.70
Subnet (example 192.168.1.0/26): 192.168.1.0/26
192.168.1.70 does not belong to 192.168.1.0/26
```

Input yang salah:
```
Choose (0-4): 3
Parent network (example 192.168.10.0/24): 192.168.10.0/24
Host requirements separated by commas (example 100, 50, 20, 10): 200, 100
Not enough address space in the parent network
```

## Struktur Repository
```
README.md
docs/
    01_plan.md
    02_requirements.md
    03_use_case/
        use_case_diagram.png
        use_cases.md
    04_design.md
    05_testing.md
    slides.pdf
src/
    vlsmcli.py       menu utama, input dan output
    subnet_calc.py   perhitungan subnet dan kebutuhan host
    vlsm.py          alokasi VLSM dan pengecekan IP
    validators.py    pengecekan input
```