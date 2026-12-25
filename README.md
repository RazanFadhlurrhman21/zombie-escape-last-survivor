
# ZOMBIE ESCAPE: LAST SURVIVOR

## Tugas Besar Praktikum Kecerdasan Buatan

**Tema:** Game Survival dengan Sistem Agen Cerdas Terintegrasi

**Program Studi:** Teknik Komputer  
**Institusi:** Telkom University Surabaya  
**Tahun:** 2026

---

## 1. Deskripsi Proyek

Zombie Escape: Last Survivor merupakan permainan survival berbasis grid yang dikembangkan menggunakan Python dan Pygame.

Dalam permainan ini, pemain berperan sebagai agen penyintas yang harus menjelajahi lingkungan kota, mengunjungi beberapa lokasi persediaan, menghindari bangunan yang menjadi penghalang, dan mencapai zona evakuasi.

Sistem menggunakan tiga modul kecerdasan buatan:

1. Breadth First Search (BFS)
2. A* Search
3. Fuzzy Logic Mamdani

Ketiga modul diintegrasikan dengan sistem pengelolaan misi dan pergerakan otomatis sehingga agen dapat menentukan tujuan dan mencari jalur menuju lokasi tersebut.

## 2. Teknologi yang Digunakan

- Python
- Pygame CE
- Matplotlib
- Struktur data Priority Queue
- Algoritma BFS
- Algoritma A*
- Logika Fuzzy Mamdani

## 3. Fitur Utama

### A. City Map

Lingkungan permainan menggunakan grid berukuran 15 × 15 dengan beberapa jenis medan:

| Jenis Medan | Biaya |
|---|---:|
| Normal Road | 1 |
| Rubble Road | 3 |
| Danger Zone | 5 |
| Building | Blocked |

### B. Mission Locations

Terdapat satu titik awal dan tujuh lokasi tujuan:

| Simbol | Lokasi |
|---|---|
| S | Starting Point |
| F | Food Supply |
| W | Water Supply |
| R | Radio Station |
| M | Medical Supply |
| B | Battery Supply |
| H | Safe House |
| E | Evacuation Zone |

Agen harus mengumpulkan minimal tiga jenis persediaan sebelum menuju Evacuation Zone.

### C. Breadth First Search (BFS)

BFS digunakan untuk mencari jalur dengan jumlah langkah minimum.

Hasil pencarian meliputi:
- Jalur yang ditemukan.
- Jumlah langkah.
- Total biaya perjalanan.
- Jumlah simpul yang diperiksa.
- Waktu eksekusi.

### D. A* Search

A* digunakan untuk mencari jalur dengan mempertimbangkan biaya perjalanan dan estimasi jarak menuju tujuan.

Rumus yang digunakan:

f(n) = g(n) + h(n)

Heuristik menggunakan Manhattan Distance:

h(n) = (|r1-r2| + |c1-c2|) × 1

Heuristik tersebut bersifat admissible karena biaya minimum setiap perpindahan adalah 1 dan pergerakan menggunakan empat arah.

### E. Fuzzy Logic Mamdani

Sistem Fuzzy digunakan untuk menentukan prioritas tujuan berdasarkan dua variabel masukan:

1. Energy Level (0–100)
2. Danger Level (0–100)

Masing-masing variabel memiliki tiga himpunan fuzzy:
- Rendah
- Sedang
- Tinggi

Output sistem adalah Safety Priority dengan tiga himpunan:
- Rendah
- Sedang
- Tinggi

Sistem menggunakan sembilan aturan fuzzy dengan metode Mamdani dan defuzzifikasi Centroid.

Pemetaan keputusan awal:

| Prioritas | Tujuan |
|---|---|
| Rendah | Food Supply |
| Sedang | Medical Supply |
| Tinggi | Safe House |

Hasil Fuzzy kemudian digunakan oleh Mission Manager untuk menentukan tujuan berikutnya. A* mencari jalur menuju tujuan tersebut.

Jika minimal tiga persediaan telah dikumpulkan, sistem mengarahkan agen menuju Evacuation Zone.

### F. Automatic Movement

Karakter dapat bergerak otomatis mengikuti jalur yang dihasilkan algoritma pencarian.

### G. Mission Manager

Mission Manager bertugas:
- Mencatat lokasi yang telah dikunjungi.
- Menghitung jumlah persediaan yang dikumpulkan.
- Memilih tujuan berikutnya.
- Memperbarui kondisi energi dan bahaya dalam simulasi.
- Mengarahkan agen menuju zona evakuasi setelah persediaan mencukupi.

## 4. Struktur Folder Proyek

```text
ZombieEscape/
│
├── ai/
│   ├── bfs.py
│   ├── astar.py
│   └── fuzzy.py
│
├── game/
│   ├── map.py
│   ├── player.py
│   ├── agent.py
│   └── mission.py
│
├── assets/
│
├── config.py
├── main.py
├── experiments.py
├── fuzzy_experiments.py
│
├── hasil_eksperimen_pencarian.csv
├── hasil_eksperimen_fuzzy.csv
│
├── grafik_fuzzy_energi.png
├── grafik_fuzzy_bahaya.png
├── grafik_fuzzy_prioritas.png
│
├── requirements.txt
└── README.md
```

## 5. Persyaratan Instalasi

Pastikan Python sudah terinstal.

Pustaka yang digunakan tercantum di requirements.txt:

- pygame-ce
- matplotlib

### Instalasi Pustaka

Buka terminal pada folder ZombieEscape.

Jalankan:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Jika belum membuat virtual environment, buat dengan:

```powershell
py -m venv .venv
```

Kemudian instal pustaka menggunakan:

```powershell
.\.venv\Scripts\python.exe -m pip install pygame-ce matplotlib
```

## 6. Cara Menjalankan Program

Pastikan terminal berada di folder utama ZombieEscape.

Jalankan program utama:

```powershell
.\.venv\Scripts\python.exe main.py
```

### Menjalankan Eksperimen BFS dan A*

```powershell
.\.venv\Scripts\python.exe experiments.py
```

Hasil akan disimpan dalam:

hasil_eksperimen_pencarian.csv

### Menjalankan Eksperimen Fuzzy

```powershell
.\.venv\Scripts\python.exe fuzzy_experiments.py
```

Hasil akan disimpan dalam:

- hasil_eksperimen_fuzzy.csv
- grafik_fuzzy_energi.png
- grafik_fuzzy_bahaya.png
- grafik_fuzzy_prioritas.png

## 7. Kontrol Permainan

| Tombol | Fungsi |
|---|---|
| B | Menjalankan BFS |
| A | Menjalankan A* |
| G | Menjalankan Fuzzy + A* |
| SPACE | Memulai gerakan otomatis |
| 1 | Preset energi 90, bahaya 10 |
| 2 | Preset energi 20, bahaya 90 |
| 3 | Preset energi 50, bahaya 50 |
| Q | Mengurangi energi |
| E | Menambah energi |
| Z | Mengurangi tingkat bahaya |
| X | Menambah tingkat bahaya |
| R | Reset permainan |
| ESC | Keluar dari permainan |

## 8. Hasil Pengujian

### Eksperimen BFS dan A*

Pengujian dilakukan pada lima pasangan titik dengan sepuluh kali pengulangan untuk setiap algoritma.

Hasil pengujian mencakup jumlah langkah, total biaya, simpul yang diperiksa, dan rata-rata waktu eksekusi.

Contoh hasil pengujian:

- Pada pasangan Water to Radio, BFS menghasilkan biaya 9.
- Pada pasangan yang sama, A* menghasilkan biaya 7.

Hasil menunjukkan bahwa BFS mengutamakan jumlah langkah minimum, sedangkan A* mempertimbangkan biaya jalur.

### Eksperimen Fuzzy

Pengujian dilakukan menggunakan delapan kombinasi energi dan bahaya, termasuk nilai batas 0 dan 100.

Sistem menghasilkan tiga kelompok prioritas dan tiga variasi tujuan, yaitu Food Supply, Medical Supply, dan Safe House.

Ketiga grafik fungsi keanggotaan digunakan untuk mendokumentasikan proses Fuzzifikasi dan rancangan output.

## 9. Keterbatasan Sistem

- Nilai energi dan bahaya merupakan data simulasi, bukan pembacaan sensor fisik.
- Peta dan biaya medan mengikuti konfigurasi yang telah ditentukan.
- Sistem menggunakan BFS, A*, dan Fuzzy, tanpa Genetic Algorithm.
- Aturan pemilihan misi menggunakan prioritas Fuzzy dan pemilihan biaya perjalanan A*.

## 10. Daftar Pustaka dan Sumber

1. Modul Tugas Besar Praktikum Kecerdasan Buatan, Telkom University Surabaya, 2026.
2. Python Software Foundation. Python Documentation. https://docs.python.org/3/
3. Pygame Community Edition Documentation. https://pyga.me/docs/
4. Matplotlib Documentation. https://matplotlib.org/stable/
5. Russell, S. J., & Norvig, P. (2020). Artificial Intelligence: A Modern Approach (4th ed.). Pearson.

## 11. Pernyataan Penggunaan Bantuan AI

Dalam pengembangan proyek ini, bantuan AI dari ChatGPT (OpenAI) digunakan untuk membantu memahami konsep algoritma, menyusun rancangan sistem, memberikan saran implementasi kode, membantu proses debugging, serta menyusun dokumentasi.

Implementasi program diuji menggunakan lingkungan Python dan Pygame. Mahasiswa bertanggung jawab untuk memeriksa, memahami, dan menjelaskan kode serta hasil pengujian yang digunakan dalam proyek.

## 12. Identitas Mahasiswa

Nama      : [Isi Nama]
NIM       : [Isi NIM]
Kelas     : [Isi Kelas]
Program Studi : Teknik Komputer
Institusi : Telkom University Surabaya

## 13. Video Demonstrasi

Link Video Demo:

[Masukkan tautan video setelah selesai direkam]
```

## 2. Setelah memasukkan kode

Tekan `Ctrl + S`.

Kemudian klik kanan pada file `README.md`, lalu pilih **Open Preview** agar kamu bisa melihat tampilannya sebagai dokumen Markdown.

<box border radius="lg" padding={3} gap={2}>
  <title size="lg">Checklist README</title>
  - [ ] Seluruh isi berhasil ditempel.
  - [ ] File tersimpan.
  - [ ] Nama, NIM, dan kelas sudah diisi.
  - [ ] Struktur folder sesuai proyek.
  - [ ] Petunjuk menjalankan program sudah sesuai.
  - [ ] Tautan video demo diisi setelah video tersedia.
</box>

**Catatan penting:** periksa kembali `requirements.txt` dan pastikan berisi:

```text
pygame-ce==2.5.9
matplotlib
```

README ini sudah mengikuti kebutuhan dokumentasi pada modul dosen. Jangan lupa mengisi identitas mahasiswa sebelum pengumpulan.

Setelah README selesai, langkah berikutnya adalah membuat **laporan resmi 5–8 halaman dengan format cover dan susunan Bab I sampai Bab V dari template dosen**.