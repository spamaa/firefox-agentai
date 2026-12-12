# Firefox AI Agent
### Penganalisis viewport browser berbasis kecerdasan buatan

<p align="center">
  🌐 <strong>Bahasa</strong>
</p>

<p align="center">
  <a href="../../README.md">English</a> |
  <a href="README.ar.md">العربية</a> |
  <a href="README.cs.md">Čeština</a> |
  <a href="README.de.md">Deutsch</a> |
  <a href="README.es.md">Español</a> |
  <a href="README.fr.md">Français</a> |
  <a href="README.hi.md">हिन्दी</a> |
  <strong>Bahasa Indonesia</strong> |
  <a href="README.it.md">Italiano</a> |
  <a href="README.ja.md">日本語</a>
  <br>
  <a href="README.ko.md">한국어</a> |
  <a href="README.nl.md">Nederlands</a> |
  <a href="README.pl.md">Polski</a> |
  <a href="README.pt.md">Português</a> |
  <a href="README.ru.md">Русский</a> |
  <a href="README.sv.md">Svenska</a> |
  <a href="README.tr.md">Türkçe</a> |
  <a href="README.uk.md">Українська</a> |
  <a href="README.zh-CN.md">简体中文</a> |
  <a href="README.zh-TW.md">繁體中文</a>
</p>

---

Agen kecerdasan buatan (AI) ringan berbasis Python yang menangkap viewport (area yang terlihat) pada browser Firefox dan menggunakan kemampuan penglihatan komputer OpenAI untuk menganalisis konten di layar serta memberikan respons yang sesuai dengan konteks.

Aplikasi ini memungkinkan pengguna menganalisis konten browser yang terlihat dengan menekan pintasan keyboard yang dapat dikonfigurasi. Perilakunya dikendalikan melalui prompt yang dapat disesuaikan sehingga aplikasi dapat digunakan untuk berbagai tujuan tanpa mengubah kode aplikasi.

Proyek ini tersedia dengan nama **foxagent**.

---

## 1. Pendahuluan

Firefox AI Agent adalah aplikasi desktop yang menggabungkan fungsi pengambilan tangkapan layar dengan analisis gambar berbasis kecerdasan buatan.

Aplikasi ini tidak berinteraksi secara langsung dengan struktur internal halaman browser. Sebagai gantinya, aplikasi menangkap jendela Firefox yang terlihat dan mengirimkan hasil tangkapan layar ke klien visi yang dapat dikonfigurasi.

Model AI menganalisis tangkapan layar sesuai dengan instruksi yang ditentukan dalam `config.json`.

Aplikasi ini merupakan alat analisis berbasis AI, bukan sistem otomatisasi browser otonom.

Aplikasi ini tidak menjelajahi situs web secara mandiri, mengeklik elemen, mengisi formulir, ataupun menjalankan tindakan di browser.

## 2. Fitur

- Menangkap viewport browser Firefox yang terlihat.
- Menganalisis tangkapan layar menggunakan kemampuan visual OpenAI.
- Prompt AI yang dapat dikonfigurasi tanpa mengubah kode aplikasi.
- Lokasi penyimpanan tangkapan layar yang dapat dikonfigurasi.
- Pintasan keyboard yang dapat dikonfigurasi.
- Tiga implementasi klien visi: OpenAI, Mock, dan Manual.
- Beberapa analisis secara berurutan dalam satu sesi aplikasi.
- Perlindungan terhadap permintaan analisis yang dijalankan secara bersamaan.
- Penyimpanan tangkapan layar secara lokal.
- Arsitektur modular berdasarkan antarmuka abstrak VisionClient.
- Pengujian unit dan pengujian integrasi.

### Klien Visi yang Didukung

| Klien | Deskripsi |
|---|---|
| `openai` | Melakukan analisis gambar secara nyata menggunakan API OpenAI. |
| `mock` | Menyimulasikan respons AI untuk pengujian aplikasi. |
| `manual` | Menyediakan titik ekstensi untuk implementasi analisis khusus yang ditentukan oleh pengguna. |

## 3. Persyaratan

### Platform yang Didukung

- Sistem operasi: Windows 10 / Windows 11.
- Browser: Mozilla Firefox.
- Python: versi 3.12 atau yang lebih baru.
- PowerShell: diperlukan untuk instalasi dan menjalankan aplikasi.

Saat ini, aplikasi hanya mendukung Windows dan Mozilla Firefox.

### Menginstal Python

1. Unduh penginstal Python dari situs web resmi:

   https://www.python.org/downloads/windows/

2. Jalankan penginstal.
3. Aktifkan opsi untuk menambahkan Python ke PATH.
4. Pastikan Python Launcher telah diinstal.
5. Verifikasi instalasi melalui PowerShell:

```powershell
py --version
```

Perintah tersebut seharusnya menampilkan Python 3.12 atau versi yang lebih baru.

## 4. Instalasi

### 4.1. Mengkloning Repositori

```powershell
git clone https://github.com/spamaa/firefox-agentai.git
cd firefox-agentai
```

### 4.2. Menginstal Dependensi

Aplikasi menggunakan instalasi Python global. Aplikasi ini tidak memerlukan lingkungan virtual.

Dependensi proyek tercantum dalam `requirements.txt`.

Instal dependensi tersebut menggunakan perintah berikut:

```powershell
py -m pip install -r requirements.txt
```

Paket Python yang diperlukan adalah:

- `pywin32`
- `mss`
- `Pillow`
- `psutil`
- `pywinauto`
- `openai`

Jika terdapat pustaka yang diperlukan tetapi belum terinstal, instal pustaka tersebut menggunakan pengelola paket Python global:

```powershell
py -m pip install package_name
```

**Penting:** Perintah di atas menginstal paket ke lingkungan Python global, bukan ke lingkungan virtual.

## 5. Konfigurasi OpenAI

Untuk menggunakan klien visi OpenAI, Anda memerlukan kunci API OpenAI.

### 5.1. Mendapatkan Kunci API

1. Buka platform API OpenAI:

   https://platform.openai.com/

2. Masuk ke akun Anda.
3. Buka bagian "API Keys".
4. Buat kunci API baru.
5. Salin kunci tersebut dan simpan di tempat yang aman.

### 5.2. Mengonfigurasi Kunci API

Aplikasi membaca kunci API dari variabel lingkungan `OPENAI_API_KEY`.

Untuk sesi PowerShell saat ini:

```powershell
$env:OPENAI_API_KEY = "your-api-key"
```

Untuk mengonfigurasi variabel tersebut secara permanen bagi akun pengguna Windows Anda:

```powershell
setx OPENAI_API_KEY "your-api-key"
```

Setelah menggunakan `setx`, buka jendela PowerShell baru.

**Peringatan keamanan:**

- Jangan pernah memasukkan kunci API Anda yang sebenarnya ke dalam `config.json`.
- Jangan pernah menyertakan kunci API dalam commit ke GitHub.
- Jangan pernah membagikan kunci API Anda secara publik.
- Jangan menyertakan kunci API yang sebenarnya dalam tangkapan layar atau dokumentasi.

### 5.3. Penagihan API dan Pemilihan Model

Langganan ChatGPT tidak secara otomatis mencakup penggunaan API OpenAI.

Akses API dan penagihannya dikelola secara terpisah dari langganan ChatGPT.

Penggunaan API mungkin memerlukan akun penagihan yang dikonfigurasi dengan benar dan saldo yang mencukupi.

Biaya API bergantung pada model yang dipilih dan jumlah permintaan.

Variabel lingkungan `OPENAI_MODEL` menentukan model yang digunakan untuk analisis.

Sebagai contoh:

```powershell
$env:OPENAI_MODEL = "your-supported-model"
```

Gunakan model dengan kemampuan analisis gambar yang didukung oleh aplikasi.

## 6. Konfigurasi Aplikasi

Perilaku aplikasi dikendalikan melalui `config.json`.

File konfigurasi memungkinkan pengguna mengubah instruksi analisis dan pengaturan aplikasi tanpa memodifikasi kode sumber.

### Kolom Konfigurasi

| Kolom | Deskripsi |
|---|---|
| `prompt` | Instruksi yang menentukan tindakan yang harus dilakukan model AI terhadap tangkapan layar yang diperoleh. |
| `viewport_path` | Jalur lokasi penyimpanan tangkapan layar. Lokasi ini dapat disesuaikan. |
| `vision_client` | Memilih klien visi: `manual`, `mock`, atau `openai`. |
| `hotkey` | Pintasan keyboard yang dapat dikonfigurasi untuk memulai analisis. |
| `exit_hotkey` | Pintasan keyboard yang dapat dikonfigurasi untuk menghentikan aplikasi melalui konsol. |

### Lokasi Tangkapan Layar yang Dapat Dikonfigurasi

Pengaturan `viewport_path` menentukan lokasi penyimpanan tangkapan layar viewport Firefox.

Sebagai contoh:

```json
"viewport_path": "captures/viewport.png"
```

Jalur tersebut dapat diubah ke lokasi file lain dengan mengedit `config.json`.

Hal ini memungkinkan pengguna memilih lokasi penyimpanan tangkapan layar tanpa memodifikasi kode sumber aplikasi.

### Pintasan Keyboard yang Dapat Dikonfigurasi

Pintasan keyboard aplikasi tidak ditetapkan secara permanen dalam kode sumber. Kedua pintasan dapat diubah dalam `config.json`.

- `hotkey` menentukan pintasan yang digunakan untuk memulai analisis viewport.
- `exit_hotkey` menentukan pintasan yang digunakan untuk menghentikan aplikasi.

Sebagai contoh:

```json
"hotkey": "ctrl+alt+f12",
"exit_hotkey": "ctrl+c"
```

Nilai-nilai tersebut digunakan dalam contoh konfigurasi. Pengguna dapat menggantinya dengan kombinasi tombol lain yang didukung.

Pintasan keluar yang dikonfigurasi akan menghentikan aplikasi ketika konsol PowerShell memiliki fokus. Pintasan tersebut tidak menonaktifkan fungsi standar Ctrl+C untuk menyalin di Firefox.

### Prompt yang Dapat Dikonfigurasi

Kolom `prompt` sangat penting.

Kolom ini menentukan tujuan analisis dan cara model AI harus menafsirkan gambar yang diambil.

Pengguna dapat menyesuaikan prompt untuk mengadaptasi aplikasi terhadap berbagai tugas.

Sebagai contoh, agen dapat dikonfigurasi untuk:

- Menganalisis pertanyaan wawancara teknis.
- Menjawab pertanyaan wawancara kerja.
- Menjelaskan kode sumber yang ditampilkan di browser.
- Menganalisis kesalahan kompiler dan pesan diagnostik.
- Meringkas artikel.
- Menerjemahkan atau menjelaskan konten yang terlihat.
- Menganalisis dokumentasi teknis.

Tidak diperlukan perubahan kode sumber aplikasi untuk menyesuaikannya dengan berbagai kasus penggunaan tersebut.

### Contoh 1: Wawancara Teknis tentang Embedded C

```json
{
    "prompt": "Analisis tangkapan layar terlampir.\n\nTangkapan layar tersebut berisi pertanyaan wawancara teknis tentang Embedded C.\n\nBaca pertanyaannya dan siapkan jawaban yang ringkas dalam bahasa Inggris. Waktu yang diperlukan untuk membaca jawaban tidak boleh lebih dari 2 menit.\n\nJangan terjemahkan pertanyaannya. Berikan jawaban langsung dengan gaya seperti saat menjawab dalam wawancara kerja.",
    "viewport_path": "captures/viewport.png",
    "vision_client": "openai",
    "hotkey": "ctrl+alt+f12",
    "exit_hotkey": "ctrl+c"
}
```

### Contoh 2: Pertanyaan Umum Wawancara Kerja dengan Jawaban dalam Bahasa Polandia

```json
{
    "prompt": "Analisis tangkapan layar terlampir.\n\nTangkapan layar tersebut berisi pertanyaan wawancara kerja.\n\nBaca pertanyaannya dan siapkan jawaban yang ringkas dalam bahasa Polandia. Waktu yang diperlukan untuk membaca jawaban tidak boleh lebih dari 2 menit.\n\nJangan terjemahkan pertanyaannya. Berikan jawaban langsung dengan gaya seperti saat menjawab dalam wawancara kerja.",
    "viewport_path": "captures/viewport.png",
    "vision_client": "openai",
    "hotkey": "ctrl+alt+f12",
    "exit_hotkey": "ctrl+c"
}
```

Prompt ditulis dalam bahasa Indonesia, tetapi dapat menginstruksikan model untuk memberikan jawaban dalam bahasa apa pun yang ditentukan.

**Penting:** File `config.json` dapat dimodifikasi secara bebas. Perubahan pada file konfigurasi ini tidak dianggap sebagai perubahan kode sumber berdasarkan ketentuan FoxAgent Shareware License.

## 7. Penggunaan

### 7.1. Menyiapkan Firefox

Contoh halaman HTML tersedia di:

```text
sample_questions/
```

Salah satu contohnya adalah:

```text
sample_questions/embedded_c_test_02.html
```

Sebelum memulai analisis, pastikan bahwa:

1. Jendela Firefox hanya memiliki satu tab, yaitu halaman yang akan dianalisis.
2. Seluruh jendela Firefox terlihat di layar.
3. Tidak ada jendela lain yang menutupi bagian mana pun dari jendela Firefox.
4. Jendela Firefox aktif dan memiliki fokus keyboard.
5. Jendela Firefox tetap memiliki fokus selama seluruh proses analisis berlangsung.

**Penting:**

- Tekan pintasan analisis yang telah dikonfigurasi ketika jendela Firefox yang akan dianalisis memiliki fokus keyboard, bukan ketika konsol PowerShell memiliki fokus.
- Jangan beralih ke aplikasi atau jendela lain selama proses analisis.
- Jangan meminimalkan atau menutupi jendela Firefox saat tangkapan layar sedang diambil.

Jika terdapat beberapa jendela Firefox yang terbuka, aktifkan jendela yang berisi halaman yang ingin Anda analisis sebelum menekan pintasan analisis.

### 7.2. Menjalankan Aplikasi

Dari direktori utama proyek, jalankan perintah berikut:

```powershell
py .\src\main.py
```

Aplikasi menampilkan informasi lisensi dan pesan awal saat dijalankan di konsol PowerShell.

### 7.3. Memulai Analisis

Tekan pintasan keyboard yang dikonfigurasi dalam kolom `hotkey` pada `config.json`.

Contoh konfigurasi menggunakan pintasan berikut:

```text
Ctrl + Alt + F12
```

Aplikasi akan:

1. Mengidentifikasi jendela Firefox yang aktif.
2. Menentukan viewport browser.
3. Menangkap viewport yang terlihat.
4. Menyimpan tangkapan layar di lokasi yang ditentukan oleh `viewport_path`.
5. Mengirimkan tangkapan layar ke klien visi yang dikonfigurasi.
6. Menampilkan respons yang diperoleh di konsol.

### 7.4. Beberapa Analisis

Anda dapat menekan pintasan analisis yang telah dikonfigurasi beberapa kali selama satu sesi aplikasi untuk menganalisis kembali viewport Firefox yang sedang terlihat.

Setiap permintaan akan menangkap viewport saat ini dan mengirimkannya ke model AI yang dikonfigurasi.

Analisis dijalankan secara berurutan.

Aplikasi tidak menjalankan beberapa permintaan analisis secara bersamaan.

Jika analisis sebelumnya masih berlangsung, penekanan pintasan analisis berikutnya akan diabaikan dan pesan berikut akan ditampilkan:

```text
Analysis already running. Hotkey ignored.
```

Setelah analisis sebelumnya selesai, pintasan dapat digunakan kembali.

### 7.5. Pintasan Keyboard

Pintasan keyboard dapat dikonfigurasi melalui `config.json`.

| Kolom konfigurasi | Nilai contoh | Tindakan |
|---|---|---|
| `hotkey` | `Ctrl+Alt+F12` | Memulai analisis viewport baru. |
| `exit_hotkey` | `Ctrl+C` | Menghentikan aplikasi. |

Nilai yang ditampilkan di atas merupakan contoh dari konfigurasi yang disediakan. Nilai tersebut bukan pintasan tetap aplikasi.

**Penting:** Pintasan keluar yang dikonfigurasi akan menghentikan aplikasi ketika konsol PowerShell memiliki fokus. Ctrl+C tetap menjalankan fungsi standar untuk menyalin di Firefox.

## 8. Contoh Pertanyaan

Direktori `sample_questions/` berisi contoh halaman HTML yang ditujukan untuk mendemonstrasikan dan menguji kemampuan aplikasi.

Halaman-halaman tersebut dapat dibuka di Firefox dan dianalisis menggunakan prompt AI yang telah dikonfigurasi.

Contoh:

```text
sample_questions/
    embedded_c_test_02.html
```

Contoh yang tersedia tidak terbatas pada Embedded C. Pada dasarnya, konten apa pun yang dapat ditampilkan dengan jelas dalam viewport Firefox berpotensi untuk dianalisis.

## 9. Penanganan Kesalahan dan Pemecahan Masalah

Aplikasi ini memiliki mekanisme penanganan kesalahan untuk berbagai masalah operasional yang umum terjadi.

Tabel berikut menjelaskan beberapa masalah yang sering ditemui.

| Masalah | Kemungkinan penyebab | Solusi yang disarankan |
|---|---|---|
| `OPENAI_API_KEY is not set` | Variabel lingkungan untuk kunci API belum ditetapkan. | Konfigurasikan `OPENAI_API_KEY` di PowerShell. |
| `401 Incorrect API key` | Kunci API tidak valid, telah kedaluwarsa, atau salah. | Buat kunci API baru dan perbarui variabel lingkungan. |
| Tidak ada respons analisis | Masalah konfigurasi atau kegagalan komunikasi dengan API. | Periksa variabel lingkungan, konfigurasi API, dan koneksi jaringan. |
| Jendela Firefox tidak ditemukan | Firefox tidak berjalan atau jendelanya tidak dapat dideteksi. | Jalankan Firefox dan coba kembali. |
| Tidak dapat menentukan viewport | Geometri jendela Firefox tidak dapat ditentukan. | Periksa kondisi dan visibilitas jendela Firefox. |
| Konfigurasi tidak valid | Nilai yang salah atau tidak tersedia dalam `config.json`. | Periksa sintaks JSON dan kolom konfigurasi. |
| `Analysis already running. Hotkey ignored.` | Permintaan analisis sebelumnya belum selesai. | Tunggu hingga analisis yang sedang berlangsung selesai. |

Jangan pernah menyertakan kunci API yang sebenarnya dalam log diagnostik, tangkapan layar, atau laporan yang dibagikan secara publik.

## 10. Arsitektur

Aplikasi menggunakan arsitektur modular dengan tanggung jawab masing-masing komponen yang dipisahkan secara jelas.

### Alur Pemrosesan

```text
HotkeyListener
     |
     v
FirefoxDetector
     |
     v
FirefoxViewport
     |
     v
ScreenCapture
     |
     v
VisionClient
     |
     +---- ManualVisionClient
     |
     +---- MockVisionClient
     |
     +---- OpenAIVisionClient
     |
     v
Keluaran konsol
```

### Tanggung Jawab Komponen

| Komponen | Tanggung jawab |
|---|---|
| `HotkeyListener` | Mendeteksi pintasan keyboard yang telah dikonfigurasi. |
| `FirefoxDetector` | Mengidentifikasi jendela Firefox. |
| `FirefoxViewport` | Menentukan geometri viewport Firefox. |
| `ScreenCapture` | Menangkap area layar yang ditentukan. |
| `VisionClient` | Mendefinisikan antarmuka abstrak untuk analisis gambar. |
| `ManualVisionClient` | Menyediakan implementasi analisis manual. |
| `MockVisionClient` | Menyimulasikan respons untuk keperluan pengujian. |
| `OpenAIVisionClient` | Berkomunikasi dengan API OpenAI. |

### Ekstensibilitas

`VisionClient` merupakan antarmuka abstrak.

Desain ini memungkinkan penambahan klien visi atau implementasi analisis khusus tanpa perlu mendesain ulang komponen aplikasi lainnya.

## 11. Menjalankan Pengujian

Proyek ini mencakup pengujian unit untuk masing-masing komponen aplikasi dan pengujian integrasi untuk klien OpenAI.

Pengujian dijalankan menggunakan instalasi Python global.

Untuk menjalankan seluruh rangkaian pengujian dari direktori utama proyek:

```powershell
py -m unittest discover -s tests -v
```

Opsi `-v` mengaktifkan keluaran terperinci yang menampilkan hasil setiap pengujian.

Lingkungan Python global harus memiliki semua dependensi yang diperlukan.

## 12. Keterbatasan

Aplikasi ini memiliki beberapa keterbatasan operasional yang penting.

### Analisis Berbasis Tangkapan Layar

Agen menangkap konten yang terlihat di layar, bukan mengambil konten halaman secara langsung dari Firefox.

Agen tidak melakukan tindakan berikut:

- Membaca kode sumber HTML suatu halaman.
- Mengakses DOM browser.
- Mengambil elemen halaman yang tersembunyi.
- Menggulir halaman secara otomatis.
- Menganalisis konten di luar viewport yang ditangkap.

### Persyaratan Visibilitas Jendela

Seluruh jendela Firefox yang berisi halaman yang dianalisis harus terlihat.

Tidak boleh ada jendela lain yang menutupinya, bahkan sebagian.

Aplikasi menganalisis area layar yang ditangkap, bukan dokumen browser yang terisolasi.

### Keterbacaan Gambar

Kualitas analisis bergantung pada beberapa faktor:

- Resolusi layar.
- Ukuran teks.
- Kualitas gambar.
- Visibilitas konten.
- Kontras dan keterbacaan.

Konten yang terlalu kecil, tertutup, atau berada di luar viewport yang terlihat mungkin tidak dapat ditafsirkan dengan benar.

### Keterbatasan Respons AI

Respons yang dihasilkan oleh AI dapat mengandung kesalahan atau ketidakakuratan.

Pengguna harus memverifikasi informasi teknis yang penting secara mandiri dan tidak boleh menganggap konten yang dihasilkan oleh AI sebagai sumber informasi yang dijamin kebenarannya.

## 13. Privasi dan Keamanan

### Penyimpanan Tangkapan Layar

Aplikasi menyimpan hasil tangkapan layar secara lokal.

Lokasi default ditentukan dalam `config.json`:

```json
"viewport_path": "captures/viewport.png"
```

Pengaturan `viewport_path` dapat diubah untuk menentukan lokasi penyimpanan tangkapan layar yang berbeda.

Tangkapan layar dapat berisi informasi apa pun yang terlihat dalam viewport Firefox.

Pengguna harus memastikan bahwa layar tidak menampilkan informasi sensitif atau rahasia sebelum memulai analisis.

### Pengiriman Data ke API OpenAI

Saat menggunakan klien visi `openai`, tangkapan layar yang diperoleh dikirimkan ke API OpenAI untuk dianalisis.

Artinya, informasi yang terlihat dalam tangkapan layar dapat dibagikan kepada layanan eksternal.

Pengguna harus meninjau kebijakan penggunaan data dan privasi API OpenAI yang berlaku sebelum menggunakan aplikasi untuk memproses informasi rahasia.

### Keamanan Kunci API

Kunci API OpenAI harus disimpan dalam variabel lingkungan.

Jangan pernah menyertakan kunci API dalam commit ke repositori ataupun memasukkannya ke dalam file konfigurasi.

### Praktik Pengelolaan Repositori yang Baik

Sebelum memublikasikan repositori, pastikan repositori tidak berisi:

- Kunci API yang sebenarnya.
- Tangkapan layar pribadi.
- Data konfigurasi sensitif.
- Informasi pribadi atau rahasia.

Direktori `captures/` ditujukan untuk menyimpan tangkapan layar secara lokal dan tidak boleh berisi gambar pribadi dalam commit ke repositori publik.

## 14. Lisensi

Firefox AI Agent didistribusikan berdasarkan **FoxAgent Shareware License, Versi 1.0**.

Program ini BUKAN perangkat lunak gratis (freeware).

Hak untuk menginstal dan menggunakan Program mensyaratkan pembayaran biaya lisensi satu kali sebesar minimal USD 1,00 per pengguna per stasiun kerja.

Setiap akun pengguna individual yang digunakan untuk menginstal Program memerlukan pembayaran biaya lisensi tersendiri.

Setiap komputer fisik dan setiap mesin virtual dianggap sebagai stasiun kerja yang terpisah.

Pendistribusian ulang versi asli Program yang tidak dimodifikasi diizinkan tanpa pembayaran atau persetujuan terlebih dahulu dari Pembuat.

Modifikasi kode sumber memerlukan persetujuan tertulis secara tegas dan terlebih dahulu dari Pembuat serta pembayaran biaya lisensi yang disepakati secara terpisah.

Modifikasi `config.json` secara tegas diizinkan tanpa memerlukan persetujuan atau pembayaran tambahan.

Ketentuan lisensi selengkapnya tersedia dalam:

```text
LICENSE.md
```

### Pembuat

**Grzegorz Dymek – GJP.data**

Email: g_dymek@o2.pl

PayPal: https://paypal.me/foxagentai

---

**Firefox AI Agent – Penganalisis viewport browser berbasis kecerdasan buatan**

**FoxAgent Shareware License – Versi 1.0**