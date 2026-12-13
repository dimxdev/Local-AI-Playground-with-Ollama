[English](README.md) | **Bahasa Indonesia**

# Local AI Playground with Ollama

Proyek percobaan kecil untuk menjalankan model bahasa secara lokal dengan [Ollama](https://ollama.com) dan Python. Proyek ini mendefinisikan tiga asisten kustom melalui `Modelfile` Ollama (masing-masing dengan system prompt sendiri) dan tiga skrip Python singkat untuk berinteraksi dengannya: obrolan teks biasa, contoh deskripsi gambar (masukan multimodal), dan contoh pemanggilan alat (tool calling) yang memungkinkan model membaca penggunaan CPU, RAM, dan disk pada PC.

Semuanya berjalan di mesin lokal melalui server Ollama. Tidak ada API cloud atau kunci API yang dipakai.

## Model kustom

| Model | Model dasar | Didefinisikan di | Fungsi |
|-------|-------------|------------------|--------|
| `dimmai:v1` | `gemma3:4b` | `Modelfile` | Asisten pribadi yang mewakili pemilik repositori. System prompt berisi profil pemilik (identitas, latar belakang, tech stack, linimasa, proyek) dan petunjuk cara menjawab. Parameter sampling: temperature 0,72, top_p 0,92, top_k 50, repeat_penalty 1,05, num_ctx 4096. |
| `dimgambarai:v3` | `gemma3:4b` | `Modelfile2` | Asisten pembaca gambar. Prompt-nya meminta model mendeskripsikan apa yang terlihat, menilai nilai seni, dan menyatakan bila gambar tidak jelas. |
| `pcmonitorai:v1` | `qwen3.5:2b` | `PCMonitorModelFile` | Pemeriksa kesehatan PC yang diperintahkan menjawab hanya jika alat sistem digunakan. Temperature 0,2. |

## Skrip

- `chat.py`: mengirim satu pesan teks tetap ke `dimgambarai:v3` dan mencetak balasannya. Ubah pesan dan nama model di dalam berkas untuk mengobrol dengan model lain.
- `main.py`: meminta nama atau jalur berkas gambar, mengirimkannya ke `dimgambarai:v3` dengan pertanyaan "Ini gambar apa ya?", lalu mencetak deskripsinya.
- `tooling.py`: mendefinisikan fungsi Python `ambil_status_simpel` yang memakai `psutil` untuk membaca persentase penggunaan CPU, RAM, dan disk. Fungsi ini diberikan sebagai alat kepada `pcmonitorai:v1`. Ketika model meminta alat tersebut, skrip menjalankannya, mengirim hasilnya kembali sebagai pesan alat, dan mencetak jawaban akhir model. Jika model tidak memanggil alat, skrip mencetak jawaban langsungnya dengan label non-tooling.

## Struktur proyek

```
Modelfile              asisten DIMMAI
Modelfile2             asisten gambar DimGambarAI
PCMonitorModelFile     asisten tooling PCMonitorAI
chat.py                contoh obrolan teks
main.py                contoh deskripsi gambar
tooling.py             contoh function calling dengan psutil
requirements.txt       ollama, psutil
```

## Memulai

Prasyarat: Ollama terpasang dan berjalan, serta Python 3.10 atau lebih baru.

1. Unduh model dasar:

   ```bash
   ollama pull gemma3:4b
   ollama pull qwen3.5:2b
   ```

2. Bangun model kustom:

   ```bash
   ollama create dimmai:v1 -f Modelfile
   ollama create dimgambarai:v3 -f Modelfile2
   ollama create pcmonitorai:v1 -f PCMonitorModelFile
   ```

3. Buat virtual environment dan pasang dependensi:

   ```bash
   python -m venv venv
   source venv/bin/activate        # Windows PowerShell: .\venv\Scripts\activate
   pip install -r requirements.txt
   ```

4. Jalankan skrip:

   ```bash
   python tooling.py   # pemeriksaan PC dengan tool calling
   python main.py      # deskripsikan gambar lokal
   python chat.py      # obrolan teks biasa
   ```

## Konteks

Proyek pribadi untuk mempelajari cara membuat model Ollama kustom dan memakai pustaka Python Ollama (teks, gambar, dan tool calling). System prompt dan pesan contoh ditulis dalam bahasa Indonesia.
