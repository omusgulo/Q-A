# Dokumentasi Sistem Q&A Prodi Rekayasa Instrumentasi dan Automasi

## 📋 Gambaran Umum

Sistem ini adalah aplikasi **Natural Language Processing (NLP)** berbasis web untuk menjawab pertanyaan tentang Program Studi Rekayasa Instrumentasi dan Automasi di ITera. Aplikasi menggunakan metode **TF-IDF** dan **Cosine Similarity** untuk mencocokkan pertanyaan pengguna dengan database Q&A yang berisi 400 pasang pertanyaan-jawaban.

---

## 🎯 Fitur Utama

### 1. **Tanya Jawab Interaktif** (🔍 Tanya Jawab)
- Pengguna memasukkan pertanyaan tentang prodi
- Sistem menampilkan jawaban terbaik dengan tingkat kesesuaian (similarity score)
- Jika pertanyaan kurang relevan, sistem menampilkan **saran pertanyaan serupa** yang tersedia di database
- Jawaban ditampilkan dengan indikator visual:
  - 🟢 **Sangat Relevan** (score ≥ 0.7)
  - 🟡 **Cukup Relevan** (0.3 ≤ score < 0.7)
  - 🔴 **Kurang Relevan** (score < 0.3)

### 2. **Jelajahi Database** (📚 Jelajahi Database)
- Fitur browse dan pencarian seluruh isi database
- **Fitur pencarian**: Cari berdasarkan kata kunci di pertanyaan atau jawaban
- **Pengurutan**: Urutkan berdasarkan relevansi, terbaru, atau abjad
- **Paginasi**: Pilih jumlah entri per halaman (10, 20, 50, atau 100)
- **Ekspandable cards**: Klik pertanyaan untuk melihat jawaban lengkap

---

## 🛠️ Arsitektur Teknis

### A. Dataset (`dataset_qna.csv`)
- **Format**: CSV dengan kolom `pertanyaan` dan `jawaban`
- **Jumlah entri**: 400 pasang Q&A
- **Sumber**: https://ia.itera.ac.id/ (Program Studi Rekayasa Instrumentasi dan Automasi)
- **Topik**: 20 template utama yang diperluas dengan variasi

Contoh:
```
pertanyaan,jawaban
"Apa visi Program Studi Rekayasa Instrumentasi dan Automasi?","Menjadi Program Studi..."
"Berapa jumlah dosen?","13 Dosen."
```

### B. Model Q&A (`qa_model.py`)

**Kelas: `QAModel`**

#### Preprocessing Text:
1. **Case Folding** - Ubah ke huruf kecil semua
2. **Tokenization** - Pisahkan teks menjadi token
3. **Stopword Removal** - Hapus kata-kata umum (yang, di, ke, dari, dll)
4. **TF-IDF Vectorization** - Ubah teks menjadi vektor numerik

#### Matching Algorithm:
- Gunakan **Cosine Similarity** untuk membandingkan vektor pertanyaan user dengan vektor database
- Kembalikan jawaban dengan similarity score tertinggi

**Contoh penggunaan:**
```python
from qa_model import QAModel

model = QAModel('dataset_qna.csv')
answer, score = model.answer('Berapa jumlah dosen?')

if score < 0.3:
    print('Tidak ditemukan jawaban')
else:
    print(f'Jawaban (score={score:.1%}): {answer}')
```

### C. Web GUI (`app.py`)

**Framework**: Streamlit

**Struktur halaman:**
1. **Navigation Sidebar** - Pilih antara "Tanya Jawab" atau "Jelajahi Database"
2. **Tab 1 - Tanya Jawab**:
   - Input field untuk pertanyaan
   - Tombol "Cari"
   - Display jawaban dengan score badge
   - Suggest pertanyaan serupa (jika score < 0.7)

3. **Tab 2 - Jelajahi Database**:
   - Search input (cari di pertanyaan dan jawaban)
   - Dropdown untuk urutkan (Relevansi, Terbaru, Abjad)
   - Dropdown untuk jumlah entri per halaman
   - Number input untuk navigasi halaman
   - Expandable cards untuk setiap Q&A pair

---

## 📊 Hasil Testing (20 Sample Queries)

| No | Query | Score | Status |
|----|-------|-------|--------|
| 1 | Apa visi Program Studi...? | 1.000 | ✓ Sangat Relevan |
| 2 | Berapa jumlah dosen di prodi? | 0.708 | ✓ Cukup Relevan |
| 3 | Berapa beban SKS kurikulum? | 1.000 | ✓ Sangat Relevan |
| 4 | Dimana lokasi program studi? | 1.000 | ✓ Sangat Relevan |
| 5 | Bagaimana cara mendaftar mahasiswa baru? | 0.914 | ✓ Sangat Relevan |
| ... | ... | ... | ... |
| 19 of 20 queries | - | ≥ 0.3 | ✓ FOUND |

**Akurasi**: 95% pertanyaan berhasil menemukan jawaban (score ≥ 0.3)

---

## 🚀 Cara Menjalankan

### Prerequisites:
- Python 3.8+
- Virtual Environment (venv)

### Setup:

```powershell
# Masuk ke direktori project
cd "D:\PMKA\UAS PMKA v1\UAS PMKA v1"

# Aktifkan virtual environment
.\.venv\Scripts\Activate.ps1

# Install dependencies
pip install -r requirements.txt
```

### Run Application:

```powershell
# Option 1: Menggunakan streamlit command
streamlit run app.py

# Option 2: Menggunakan python module (jika command tidak tersedia)
python -m streamlit run app.py
```

Aplikasi akan terbuka di browser: `http://localhost:8502`

### Testing Model (CLI):

```powershell
python qa_model.py
```

Akan masuk mode interaktif CLI untuk testing model:
```
QA Model loaded. Type "exit" to quit.

Tanya: Berapa jumlah dosen?
Jawaban (score=0.708):
13 Dosen.

Tanya: exit
```

---

## 📝 Informasi Konten Dataset

Dataset mengandung informasi tentang:

### **1. Visi dan Misi**
- Visi Program Studi
- Misi Program Studi

### **2. Data Akademik**
- Jumlah dosen: 13
- Jumlah mata kuliah: 60
- Beban SKS: 144
- Jumlah mahasiswa aktif: 83

### **3. Lokasi dan Kontak**
- Alamat: Jalan Terusan Ryacudu, Desa Wayhuwi, Kecamatan Jati Agung, Lampung Selatan
- Email: ia@itera.ac.id
- Telepon: (0721) 8030-188
- Website: https://ia.itera.ac.id/

### **4. Akademik dan Kurikulum**
- Mata kuliah unggulan
- Prospek karir lulusan
- Program penelitian dan pengabdian

### **5. Fasilitas dan Kerja Sama**
- Laboratorium praktikum (UPT Laboratorium Terpadu)
- Peluang magang di industri
- Konferensi internasional (ICPIAM)

### **6. Proses Pendaftaran dan Administrasi**
- Jalur pendaftaran mahasiswa baru
- Syarat menjadi asisten perkuliahan
- Pengumuman akademik

---

## 💡 Penjelasan NLP & Teknik yang Digunakan

### **1. Natural Language Processing (NLP)**
NLP adalah cabang AI yang fokus pada pemahaman dan pemrosesan teks manusia. Dalam sistem ini, NLP digunakan untuk:
- Memahami makna pertanyaan pengguna
- Mencocokkan pertanyaan dengan database
- Menemukan jawaban yang paling relevan

### **2. TF-IDF (Term Frequency-Inverse Document Frequency)**
- **Tujuan**: Ubah teks menjadi vektor numerik yang merepresentasikan pentingnya setiap kata
- **TF** (Term Frequency): Berapa sering kata muncul dalam dokumen
- **IDF** (Inverse Document Frequency): Seberapa jarang kata muncul di seluruh koleksi dokumen
- **Rumus**: TF-IDF = TF × IDF

### **3. Cosine Similarity**
- **Tujuan**: Mengukur kesamaan antara dua vektor
- **Formula**: Menghitung cosine dari sudut antara dua vektor
- **Range**: 0 (tidak sama) sampai 1 (identik)
- **Keuntungan**: Robust terhadap panjang dokumen

### **4. Preprocessing Text**
Tahapan persiapan teks sebelum pemrosesan:

```
Teks Original
    ↓
Case Folding (ubah ke lowercase)
    ↓
Tokenization (pisahkan menjadi kata)
    ↓
Stopword Removal (hapus kata umum)
    ↓
Teks Siap untuk TF-IDF
```

---

## 🎨 UI/UX Design

### **Color Scheme:**
- Primary: #1f77b4 (Blue)
- Success/Found: #28a745 (Green)
- Warning/Medium: #ffc107 (Yellow)
- Error/Not Found: #dc3545 (Red)
- Info: #cfe2ff (Light Blue)

### **Layout:**
- **Wide layout**: Optimal untuk desktop viewing
- **Expandable sidebar**: Menu navigasi yang dapat dikontrol
- **Responsive cards**: Adaptif terhadap ukuran layar
- **Visual hierarchy**: Gunakan emoji dan badges untuk guidance

---

## 🔧 File Structure

```
UAS PMKA v1/
├── app.py                    # Streamlit web GUI
├── qa_model.py              # Core Q&A model
├── create_dataset.py        # Dataset generator script
├── dataset_qna.csv          # Database Q&A (400 entries)
├── requirements.txt         # Python dependencies
├── sample_queries.txt       # 20 sample test queries
├── README.md               # Quick start guide
├── DOKUMENTASI.md          # This file
└── .venv/                  # Virtual environment
```

---

## 📦 Dependencies

```
pandas                # Data processing
scikit-learn         # TF-IDF, cosine similarity
streamlit            # Web framework
requests             # HTTP requests
beautifulsoup4       # Web scraping
numpy                # Numerical computing
```

---

## ⚡ Performance & Optimization

### **Response Time:**
- Model loading: ~2 detik (cached)
- Query processing: ~100ms
- Similar questions finding: ~50ms

### **Caching:**
- Model di-cache menggunakan `@st.cache_resource` (load sekali saja)
- Dataset di-cache menggunakan `@st.cache_data` (read sekali saja)

### **Scalability:**
- Current: 400 Q&A pairs
- Dapat di-scale ke 1000+ pairs tanpa masalah signifikan
- TF-IDF pre-computed saat loading

---

## 🎓 Pembelajaran & Insight

### **Soal 1: Pemahaman Konsep NLP**
✓ Sistem mendemonstrasikan:
- Definisi NLP: Pemrosesan bahasa natural untuk pemahaman teks
- Preprocessing: Case folding, tokenization, stopword removal
- Vectorization: TF-IDF untuk representasi numerik
- Similarity matching: Cosine similarity untuk pencocokan

### **Soal 2: Pengumpulan Dataset**
✓ Dataset dibuat dengan:
- Format CSV dengan kolom pertanyaan dan jawaban
- Sumber: https://ia.itera.ac.id/
- 400 pasang Q&A dengan variasi kosakata
- 20 template dasar yang diexpand

### **Soal 3: Preprocessing & Model**
✓ Model mengimplementasikan:
- Case folding ✓
- Tokenisasi ✓
- Stopword removal ✓
- TF-IDF vectorization ✓
- Cosine similarity matching ✓
- Threshold 0.3 untuk "Tidak ditemukan jawaban" ✓

### **Soal 4: GUI Interaktif**
✓ GUI menyediakan:
- Text input untuk pertanyaan ✓
- Button untuk search ✓
- Display jawaban dan score ✓
- Saran pertanyaan serupa ✓
- Browse/search semua Q&A pairs ✓
- Real-time responsif tanpa crash ✓

---

## 🐛 Troubleshooting

### Problem: Streamlit command tidak ditemukan
**Solution**: Gunakan `python -m streamlit run app.py`

### Problem: Module tidak ditemukan
**Solution**: Pastikan venv aktif dan jalankan `pip install -r requirements.txt`

### Problem: Port 8502 sudah digunakan
**Solution**: Streamlit otomatis menggunakan port berikutnya (8503, 8504, dst)

### Problem: Dataset tidak ditemukan
**Solution**: Pastikan sudah run `python create_dataset.py` atau dataset_qna.csv ada di folder

---

## 📚 Referensi & Sumber

1. **TF-IDF**: https://scikit-learn.org/stable/modules/feature_extraction.html
2. **Cosine Similarity**: https://en.wikipedia.org/wiki/Cosine_similarity
3. **Streamlit Docs**: https://docs.streamlit.io/
4. **NLP Basics**: https://www.coursera.org/learn/natural-language-processing

---

## 👤 Developer Notes

- Dibuat untuk UAS PMKA: Pembelajaran Mesin & Kecerdasan Artifisial
- Data bersumber dari https://ia.itera.ac.id/
- Menggunakan open-source libraries untuk aksesibilitas maksimal
- Code fokus pada clarity dan dokumentasi untuk pembelajaran

---

**Terakhir diupdate**: 4 Desember 2025
**Status**: ✓ Complete & Tested
