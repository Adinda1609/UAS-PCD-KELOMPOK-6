# 🖼️ Aplikasi Pengolahan Citra Digital (Image Converter) - Pro Edition

Aplikasi web modern dan interaktif untuk melakukan berbagai operasi pengolahan citra digital (Image Processing). Dibangun menggunakan **Python (Flask)** sebagai backend yang kuat dan **HTML/CSS/JS** dengan antarmuka *Glassmorphism* yang futuristik untuk pengalaman pengguna terbaik.

---

## ✨ Fitur Utama

Aplikasi ini menyediakan berbagai metode pengolahan citra yang dapat diakses melalui dashboard interaktif:

* **Thresholding (Biner):**
    * Manual Thresholding (dengan slider intensitas dinamis).
    * Otsu's Thresholding (Otomatis).
* **Operasi Morfologi:**
    * **Dilasi:** Mempertebal objek.
    * **Erosi:** Menipiskan objek.
    * **Closing:** Menutup lubang kecil pada objek.
    * **Opening:** Menghilangkan noise kecil di background.
* **Filtering (Perbaikan Citra):**
    * **Mean Filter:** Penghalusan rata-rata (Blur).
    * **Median Filter:** Penghalusan non-linear (efektif untuk noise bintik).
* **Region Filling:** Mengisi area tertutup (lubang) pada objek biner secara otomatis menggunakan algoritma Flood Fill.
* **RGB Channel Split:** Memisahkan dan menampilkan kanal warna spesifik (Merah, Hijau, Biru).
* **Fitur Tambahan UI:**
    * Live Preview Side-by-Side.
    * Animasi Scanning Effect & Blob Background.
    * History Log aktivitas pemrosesan.
    * Download hasil gambar kualitas tinggi (HD).

---

## 🛠️ Teknologi yang Digunakan

| Komponen | Teknologi |
| :--- | :--- |
| **Backend** | Python, Flask, Flask-CORS |
| **Processing** | OpenCV (cv2), NumPy, Pillow (PIL) |
| **Frontend** | HTML5, CSS3 (Modern UI/Glassmorphism), JavaScript (Fetch API) |
| **Styling** | Custom CSS, Google Fonts, Remix Icons |

---

## 🚀 Instalasi & Menjalankan Aplikasi

Ikuti langkah-langkah berikut untuk menjalankan aplikasi di komputer lokal (Localhost).

### 1. Prasyarat (Prerequisites)
Pastikan kamu sudah menginstal **Python** (versi 3.8 atau lebih baru). Jika belum, download di [python.org](https://www.python.org/).

### 2. Menjalankan Aplikasi
```bash
# 1. Clone Repository
git clone [https://github.com/Adinda1609/UAS-PCD-KELOMPOK-6.git](https://github.com/Adinda1609/UAS-PCD-KELOMPOK-6.git)
cd UAS-PCD-KELOMPOK-6

# 2. Install library dasar dari requirements :
pip install -r requirements.txt

# 3. Install library tambahan (Wajib untuk koneksi API) :
pip install flask-cors

# 4. Jalankan Aplikasi :
python app.py

