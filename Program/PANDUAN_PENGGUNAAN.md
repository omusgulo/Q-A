# 📖 Panduan Penggunaan Sistem Q&A

## 🎯 Panduan Lengkap untuk Pengguna

### Bagian 1: Memulai Aplikasi

#### Langkah 1 - Buka Terminal
Tekan `Win + R` dan ketik `powershell`, atau buka PowerShell dari Start Menu.

#### Langkah 2 - Navigasi ke Folder Project
```powershell
cd "D:\PMKA\UAS PMKA v1\UAS PMKA v1"
```

#### Langkah 3 - Aktifkan Virtual Environment
```powershell
.\.venv\Scripts\Activate.ps1
```
Anda akan melihat `(.venv)` di awal prompt jika berhasil.

#### Langkah 4 - Jalankan Aplikasi
```powershell
python -m streamlit run app.py
```

Browser akan terbuka otomatis di `http://localhost:8502`. Jika tidak, buka manual dengan URL tersebut.

---

## 🔍 Tab 1: Tanya Jawab (Search & Answer)

### Contoh 1: Pertanyaan Langsung (High Confidence)
**Input**: "Berapa jumlah dosen di prodi?"

**Output**:
```
STATUS: Sangat Relevan ✓ (Score: 70.8%)

JAWABAN:
13 Dosen.

Tingkat Kesesuaian: 70.8%
```

**Penjelasan**: Pertanyaan langsung sesuai dengan database → score tinggi → jawaban ditampilkan langsung.

---

### Contoh 2: Pertanyaan Kurang Relevan (Low Confidence)
**Input**: "Siapa yang bisa dihubungi untuk kerja sama?"

**Output**:
```
STATUS: Kurang Relevan ⚠️ (Score: 0.0%)

JAWABAN: [Pertanyaan paling mirip]
Menjadi Program Studi Rekayasa Instrumentasi dan Automasi yang unggul...

Tingkat Kesesuaian: 0.0%

💡 PERTANYAAN SERUPA YANG TERSEDIA:
  1. ✓ Apa kontak untuk kerjasama? (Score: 85.5%)
     [Click untuk lihat jawaban]
  
  2. ✓ Apa alamat email resmi prodi? (Score: 45.2%)
     [Click untuk lihat jawaban]
  
  3. ✓ Berapa nomor telepon prodi? (Score: 38.1%)
     [Click untuk lihat jawaban]
```

**Penjelasan**: Jika score terlalu rendah, sistem menampilkan pertanyaan serupa yang ada di database sebagai saran.

---

### Contoh 3: Pertanyaan Parafrase (Medium Confidence)
**Input**: "Bagaimana cara mendaftar ke prodi?"

**Output**:
```
STATUS: Cukup Relevan 🔄 (Score: 91.4%)

JAWABAN:
Pendaftaran mengikuti jalur resmi ITera, informasi dapat diakses melalui 
https://pmb.itera.ac.id/ dan situs prodi.

Tingkat Kesesuaian: 91.4%

💡 PERTANYAAN SERUPA YANG TERSEDIA:
  1. ✓ Bagaimana cara mendaftar menjadi mahasiswa baru? (Score: 98.3%)
  ...
```

**Penjelasan**: Pertanyaan parafrase diterima dan menampilkan saran untuk pertanyaan yang lebih akurat.

---

## 📚 Tab 2: Jelajahi Database (Browse & Search)

### Feature 1: Pencarian Teks
**Kasus**: Anda ingin tahu semua yang berkaitan dengan "dosen"

**Langkah**:
1. Klik Tab "📚 Jelajahi Database"
2. Di field "Cari pertanyaan:", ketik `dosen`
3. Tekan Enter atau tunggu hasil otomatis
4. Sistem menampilkan semua pertanyaan/jawaban yang mengandung kata "dosen"

**Output**:
```
DITEMUKAN: 15 dari 400 pertanyaan

[RESULTS]
1. Berapa jumlah dosen di program studi?
   [CLICK TO EXPAND] → Jawaban: 13 Dosen.

2. Bagaimana menjadi asisten perkuliahan?
   [CLICK TO EXPAND] → Jawaban: Mahasiswa aktif yang lulus...

3. (dan 12 hasil lainnya)

Menampilkan 1-10 dari 15 hasil
```

---

### Feature 2: Pengurutan Data
**Dropdown "Urutkan berdasarkan:"**

#### a) Sesuai Pencarian (Default)
- Menampilkan hasil paling relevan dengan kata kunci
- Berguna untuk menemukan hasil paling penting

#### b) Terbaru
- Menampilkan dari bawah dataset ke atas
- Berguna untuk melihat jawaban terakhir yang ditambahkan

#### c) Abjad
- Menampilkan pertanyaan dalam urutan alfabetik (A-Z)
- Berguna untuk browsing sistematis

---

### Feature 3: Paginasi
**Dropdown "Per halaman:"**
- **10**: Tampilkan 10 hasil per halaman (default)
- **20**: Tampilkan 20 hasil per halaman
- **50**: Tampilkan 50 hasil per halaman
- **100**: Tampilkan semua/100 hasil per halaman

**Contoh**:
- Total database: 400 pertanyaan
- Jika pilih 20 per halaman: 400 ÷ 20 = 20 halaman total
- Input halaman 5 → tampilkan hasil #81-100

**Number Input "Halaman:"**
- Ketik nomor halaman untuk navigasi langsung
- Range otomatis disesuaikan dengan jumlah total halaman

---

### Feature 4: Expandable Cards
Setiap pertanyaan ditampilkan dalam kartu yang dapat diklik:

```
▼ Pertanyaan: "Apa visi Program Studi Rekayasa Instrumentasi dan Automasi?"

  JAWABAN:
  Menjadi Program Studi Rekayasa Instrumentasi dan Automasi yang unggul, 
  inovatif, solutif dan diakui baik secara nasional maupun internasional...
```

**Keuntungan**:
- Hemat ruang layar
- Baca preview dari pertanyaan
- Klik untuk baca jawaban lengkap

---

## 🎨 Interpretasi Visual & Color Badges

### Score Badges

#### 🟢 HIJAU - Sangat Relevan (Score ≥ 70%)
- Jawaban sangat sesuai dengan pertanyaan
- Tingkat kepercayaan tinggi
- Langsung tampilkan jawaban utama

**Contoh Score**: 
```
Apa visi prodi? → 1.000 (100%) ✓
Berapa beban SKS? → 0.857 (85.7%) ✓
```

#### 🟡 KUNING - Cukup Relevan (30% ≤ Score < 70%)
- Jawaban cukup sesuai, mungkin parafrase
- Sebaiknya periksa saran pertanyaan serupa
- Mungkin perlu menyesuaikan phrasing

**Contoh Score**:
```
Bagaimana cara daftar? → 0.914 (91.4%) ✓
Berapa dosen? → 0.708 (70.8%) ✓
```

#### 🔴 MERAH - Kurang Relevan (Score < 30%)
- Jawaban tidak cocok
- **Tampilkan saran pertanyaan serupa**
- User disarankan mencoba pertanyaan lain

**Contoh Score**:
```
Sumber info pendaftaran mana? → 0.000 (0%) ✗
(Sistem suggest: "Bagaimana cara mendaftar...")
```

---

## 💡 Tips & Trik Penggunaan

### Tip 1: Phrasing yang Baik untuk Tab "Tanya Jawab"
❌ **Salah**: "info universitas gimana"
✓ **Benar**: "Informasi pendaftaran di mana?"

❌ **Salah**: "dosen brp?"
✓ **Benar**: "Berapa jumlah dosen?"

**Alasan**: Preprocessing model menghapus stopwords dan non-alphanum. Pertanyaan formal lebih cocok.

---

### Tip 2: Menggunakan Tab "Jelajahi Database" untuk Riset
Jika Anda ingin:
- **Melihat semua Q&A tentang materi kuliah**: Cari "mata kuliah"
- **Menemukan info kontak**: Cari "email" atau "telepon"
- **Tentang fasilitas**: Cari "laboratorium" atau "praktikum"
- **Prospek karir**: Cari "kerja" atau "industri"

---

### Tip 3: Menggunakan Saran Pertanyaan Serupa
Jika jawaban tidak memuaskan di Tab "Tanya Jawab":
1. Lihat "Pertanyaan Serupa yang Tersedia"
2. Klik salah satu yang paling sesuai
3. Sistem akan menampilkan jawaban yang lebih tepat

---

### Tip 4: Eksplorasi Penuh Database
1. Pergi ke Tab "Jelajahi Database"
2. Kosongkan field pencarian (biarkan kosong)
3. Pilih "Abjad" sebagai pengurutan
4. Set "Per halaman" ke 50
5. Tekan tombol navigasi untuk browsing sistematis

---

## 📊 Statistik Dataset

### Topik Utama (20 Kategori)

| Topik | Jumlah Variasi | Contoh Pertanyaan |
|-------|----------------|-------------------|
| Visi & Misi | 20 | "Apa visi prodi?" |
| Data Akademik | 20 | "Berapa jumlah dosen?" |
| Lokasi & Kontak | 20 | "Dimana lokasi prodi?" |
| Prospek Karir | 20 | "Apa prospek kerja lulusan?" |
| Fasilitas | 20 | "Apakah ada laboratorium?" |
| Pendaftaran | 20 | "Bagaimana cara mendaftar?" |
| Email & Telepon | 40 | "Apa email prodi?" |
| Website | 20 | "Apa website resmi prodi?" |
| Mata Kuliah | 20 | "Sebutkan mata kuliah unggulan" |
| Pengabdian | 20 | "Ada kegiatan pengabdian?" |
| Konferensi | 20 | "Ada konferensi terkait?" |
| Asisten | 20 | "Bagaimana menjadi asisten?" |
| Penelitian | 20 | "Mendukung penelitian?" |
| Magang | 20 | "Ada peluang magang?" |
| Kerja Sama | 20 | "Apa kontak kerja sama?" |
| **Total** | **400** | - |

---

## 🔬 Metode NLP yang Digunakan

### Preprocessing Pipeline

```
"Bagaimana cara mendaftar mahasiswa baru ke prodi?"
          ↓
    [CASE FOLDING]
"bagaimana cara mendaftar mahasiswa baru ke prodi?"
          ↓
    [TOKENIZATION]
["bagaimana", "cara", "mendaftar", "mahasiswa", "baru", "ke", "prodi"]
          ↓
[STOPWORD REMOVAL] (hapus: bagaimana, ke)
["cara", "mendaftar", "mahasiswa", "baru", "prodi"]
          ↓
    [TF-IDF VECTORIZATION]
Vector: [0.45, 0.32, 0.28, 0.41, 0.35]
```

### Matching dengan Cosine Similarity

```
Query Vector: [0.45, 0.32, 0.28, 0.41, 0.35]

Candidate 1: "Bagaimana cara mendaftar menjadi mahasiswa baru?"
Vector: [0.47, 0.33, 0.29, 0.40, 0.36]
Similarity: 0.9876 (99%) ✓✓✓ MATCH!

Candidate 2: "Apa visi prodi?"
Vector: [0.12, 0.08, 0.15, 0.18, 0.22]
Similarity: 0.2456 (25%) ✗ No Match

→ RETURN Candidate 1 dengan score 99%
```

---

## ❓ FAQ

### Q: Mengapa beberapa pertanyaan memberikan score 0.0?
**A**: Pertanyaan tersebut tidak memiliki vektor TF-IDF yang cukup mirip dengan pertanyaan di database. Sistem otomatis menampilkan pertanyaan serupa sebagai saran.

### Q: Bisakah saya menambah pertanyaan baru?
**A**: Saat ini tidak (read-only). Untuk menambah, edit `dataset_qna.csv` dan jalankan `python create_dataset.py` lagi, atau edit CSV langsung dan restart `app.py`.

### Q: Berapa lama waktu loading?
**A**: Pertama kali ~2 detik (loading model), setelah itu cached sehingga instant.

### Q: Bisakah diakses dari device lain?
**A**: Ya, gunakan URL: `http://[IP_ADDRESS]:8502`
Contoh: `http://192.168.1.100:8502`

### Q: Apa itu score/similarity?
**A**: Angka 0-1 yang menunjukkan seberapa mirip pertanyaan user dengan database. 1.0 = identik, 0.0 = tidak mirip.

---

## 🚀 Fitur Lanjutan (Developer)

### Mengubah Threshold
Edit `app.py` baris `if score < 0.7:` untuk mengubah kapan menampilkan saran (default: 0.7).

### Menambah Stopwords
Edit di `qa_model.py` method `_load_stopwords()` untuk menambah kata yang diabaikan.

### Mengubah Styling
Edit CSS di bagian `<style>` di `app.py` untuk custom colors dan layout.

---

## 📞 Support

Jika ada pertanyaan atau isu:
1. Baca dokumentasi di `DOKUMENTASI.md`
2. Periksa error di terminal PowerShell
3. Verifikasi file `dataset_qna.csv` ada
4. Pastikan venv aktif saat menjalankan

---

**Version**: 1.0  
**Last Updated**: 4 Desember 2025  
**Status**: ✓ Production Ready
