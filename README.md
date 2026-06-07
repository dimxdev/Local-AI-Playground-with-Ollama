# Local AI Playground with Ollama 🚀

Proyek ini adalah ruang eksperimen kecerdasan buatan lokal menggunakan **Ollama** dan **Python**. Di dalam proyek ini terdapat beberapa asisten AI kustom yang dibangun menggunakan `Modelfile` serta skrip integrasi Python untuk memanfaatkan fitur canggih seperti pengenalan gambar (Multimodal) dan pemanggilan fungsi lokal (Function Calling/Tooling).

---

## 🛠️ Fitur & Model AI Kustom

Proyek ini mendefinisikan tiga model AI kustom yang berjalan secara lokal:

1. **DIMMAI (`dimmai:v1`)**  
   * **Base Model**: `gemma3:4b`  
   * **Deskripsi**: "Wajah digital" dari Dimas Brotowali Hidayatullah (`dimxdev`). AI ini bertindak sebagai asisten pribadi yang mengetahui seluruh portofolio, perjalanan karir, keahlian, dan kepribadian Dimas, serta menjawab pertanyaan pengguna dengan gaya yang hangat seperti sahabat dekat.
   * **File Konfigurasi**: `Modelfile`

2. **DimGambarAI (`dimgambarai:v3`)**  
   * **Base Model**: `gemma3:4b`  
   * **Deskripsi**: Asisten AI pelukis yang handal dalam membaca dan mendeskripsikan nilai seni dari sebuah gambar/foto.
   * **File Konfigurasi**: `Modelfile2`

3. **PCMonitorAI (`pcmonitorai:v1`)**  
   * **Base Model**: `qwen3.5:2b`  
   * **Deskripsi**: AI auditor & health checker PC yang terintegrasi dengan utilitas sistem lokal menggunakan *Function Calling* (Tooling).
   * **File Konfigurasi**: `PCMonitorModelFile`

---

## 📂 Struktur Proyek

* `Modelfile` — Konfigurasi system prompt dan parameter untuk model **DIMMAI**.
* `Modelfile2` — Konfigurasi system prompt untuk model **DimGambarAI**.
* `PCMonitorModelFile` — Konfigurasi system prompt untuk model **PCMonitorAI**.
* `main.py` — Skrip Python untuk berinteraksi dengan **DimGambarAI** menggunakan input gambar lokal.
* `chat.py` — Skrip Python sederhana untuk melakukan percakapan teks dengan model AI.
* `tooling.py` — Skrip Python untuk menjalankan **PCMonitorAI** yang menggunakan modul `psutil` sebagai tool sistem eksternal untuk melacak CPU, RAM, dan kapasitas Disk.
* `requirements.txt` — Daftar pustaka (library) Python yang dibutuhkan.
* `.gitignore` — Konfigurasi untuk mengecualikan virtual environment dan file sampah sistem agar tidak ter-push ke git.

---

## 🚀 Panduan Setup & Instalasi

Ikuti langkah-langkah di bawah ini untuk menjalankan proyek ini di komputer lokal Anda:

### 1. Prasyarat (Prerequisites)
* **Ollama**: Pastikan Ollama sudah terinstal dan berjalan di PC Anda. Unduh di [ollama.com](https://ollama.com).
* **Python**: Menggunakan versi Python 3.10 ke atas.

### 2. Download Base Model
Buka terminal/command prompt, jalankan perintah berikut untuk mengunduh base model yang digunakan:
```bash
ollama pull gemma3:4b
ollama pull qwen3.5:2b
```

### 3. Build Model Kustom
Lakukan pembuatan (build) model kustom dari setiap konfigurasi `Modelfile` yang tersedia:
```bash
# Build model DIMMAI
ollama create dimmai:v1 -f Modelfile

# Build model DimGambarAI
ollama create dimgambarai:v3 -f Modelfile2

# Build model PCMonitorAI
ollama create pcmonitorai:v1 -f PCMonitorModelFile
```

### 4. Setup Python Environment
Buat dan aktifkan Python virtual environment, lalu instal semua dependencies:

```bash
# Membuat virtual environment
python -m venv venv

# Mengaktifkan virtual environment
# Di Windows (PowerShell):
.\venv\Scripts\activate
# Di Windows (CMD):
.\venv\Scripts\activate.bat
# Di Linux / macOS:
source venv/bin/activate

# Menginstal library pendukung
pip install -r requirements.txt
```

---

## 💻 Cara Menjalankan Program

Pastikan virtual environment Anda sudah aktif (`(venv)` muncul di awal baris terminal), lalu jalankan perintah berikut sesuai kebutuhan:

### A. Monitoring Kondisi PC (Tooling)
Menjalankan asisten AI yang memeriksa performa sistem PC Anda secara real-time:
```bash
python tooling.py
```

### B. Analisis Gambar (Multimodal)
Mendeskripsikan gambar lokal dengan AI pelukis:
```bash
python main.py
```
*Program akan meminta input nama/path file gambar (contoh: `img-1.png`).*

### C. Chatbot Sederhana
Melakukan chat teks biasa ke model:
```bash
python chat.py
```

---

## 👤 Pembuat Proyek
* **Nama**: Dimas Brotowali Hidayatullah (`dimxdev`)
* **Email**: brotowalidimas@gmail.com
* **GitHub**: [dimxdev](https://github.com/dimxdev)
* **LinkedIn**: [dimxdev](https://linkedin.com/in/dimxdev)
# Local-AI-Playground-with-Ollama
