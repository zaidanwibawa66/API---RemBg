# Background Remover API

API untuk menghapus background gambar secara otomatis menggunakan Python, FastAPI, dan library rembg.  
Project ini dibuat sebagai bagian dari kegiatan magang dan bertujuan untuk menyediakan layanan remove background secara mandiri (self-hosted).

---

## 🚀 Fitur
- Remove background gambar otomatis
- Output format PNG (background transparan)
- Kualitas tinggi (HD / hingga 4K)
- Upload gambar via multipart/form-data
- Keamanan endpoint menggunakan API Key
- Dokumentasi API otomatis (Swagger & ReDoc)
- Siap dijalankan menggunakan Docker

---

## 🛠️ Teknologi yang Digunakan
- Python 3.10
- FastAPI
- Uvicorn
- rembg
- Pillow (PIL)
- Docker

---

## 📦 Instalasi & Menjalankan Aplikasi

### 1. Build Docker Image
```bash
docker build -t removebg-api .
