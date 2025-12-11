"""Streamlit web GUI for the Q&A model with enhanced features.

Features:
- Interactive Q&A search with styling
- Similar questions suggestion when confidence is low
- Browse and search all Q&A pairs in database
- Real-time similarity matching
- Enhanced UI with logo and informative sections

Run:
    streamlit run app.py
"""
import streamlit as st
import pandas as pd
from qa_model import QAModel
import base64

@st.cache_resource
def load_model():
    return QAModel('dataset_qna.csv')

@st.cache_data
def load_dataset():
    return pd.read_csv('dataset_qna.csv')

def get_logo_svg():
    """Return SVG logo for Rekayasa Instrumentasi dan Automasi"""
    svg = """
    <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200" width="80" height="80">
        <!-- Gear (Instrumentasi) -->
        <g fill="#1f77b4">
            <circle cx="70" cy="70" r="35" fill="none" stroke="#1f77b4" stroke-width="3"/>
            <circle cx="70" cy="70" r="25" fill="none" stroke="#1f77b4" stroke-width="2"/>
            <circle cx="70" cy="70" r="8" fill="#1f77b4"/>
            <!-- Gear teeth -->
            <rect x="65" y="35" width="10" height="10" fill="#1f77b4"/>
            <rect x="65" y="115" width="10" height="10" fill="#1f77b4"/>
            <rect x="35" y="65" width="10" height="10" fill="#1f77b4"/>
            <rect x="115" y="65" width="10" height="10" fill="#1f77b4"/>
        </g>
        
        <!-- Robot arm (Automasi) -->
        <g stroke="#dc3545" stroke-width="3" fill="none">
            <line x1="140" y1="80" x2="160" y2="60"/>
            <line x1="160" y1="60" x2="170" y2="40"/>
            <circle cx="160" cy="60" r="4" fill="#dc3545"/>
            <circle cx="170" cy="40" r="5" fill="#dc3545"/>
        </g>
        
        <!-- Signal waves -->
        <g stroke="#28a745" stroke-width="2" fill="none">
            <path d="M 50 130 Q 55 120 60 130 T 70 130"/>
            <path d="M 70 135 Q 75 125 80 135 T 90 135"/>
            <path d="M 90 140 Q 95 130 100 140 T 110 140"/>
        </g>
    </svg>
    """
    return svg

st.set_page_config(
    page_title='Q&A Prodi Rekayasa Instrumentasi & Automasi', 
    layout="wide",
    initial_sidebar_state='expanded'
)

# Custom CSS styling
st.markdown("""
<style>
    /* Main Layout */
    .main {
        background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
    }
    
    /* Header Styling */
    .header-container {
        background: linear-gradient(135deg, #1f77b4 0%, #0d47a1 100%);
        padding: 40px 30px;
        border-radius: 15px;
        color: white;
        margin-bottom: 30px;
        box-shadow: 0 8px 16px rgba(0,0,0,0.1);
        text-align: center;
    }
    
    .header-container h1 {
        margin: 20px 0 10px 0;
        font-size: 2.8em;
        font-weight: bold;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.2);
    }
    
    .header-container p {
        margin: 5px 0;
        font-size: 1.1em;
        opacity: 0.95;
    }
    
    .subtitle-header {
        font-size: 1.05em;
        color: #e3f2fd;
        margin-top: 15px;
    }
    
    /* Info Cards */
    .info-card {
        background: white;
        padding: 20px;
        border-radius: 10px;
        margin: 10px 0;
        border-left: 5px solid #1f77b4;
        box-shadow: 0 2px 8px rgba(0,0,0,0.1);
    }
    
    .info-card-title {
        font-size: 1.1em;
        font-weight: bold;
        color: #1f77b4;
        margin-bottom: 8px;
    }
    
    .info-card-content {
        font-size: 0.95em;
        color: #333;
        line-height: 1.6;
    }
    
    /* Found Answer Box */
    .found-box {
        background: linear-gradient(135deg, #d4edda 0%, #c3e6cb 100%);
        padding: 20px;
        border-radius: 10px;
        border: 2px solid #28a745;
        margin: 20px 0;
        box-shadow: 0 4px 12px rgba(40,167,69,0.2);
    }
    
    .found-box h3 {
        color: #155724;
        margin-top: 0;
    }
    
    .found-box p {
        color: #155724;
        margin: 10px 0;
    }
    
    /* Not Found Box */
    .notfound-box {
        background: linear-gradient(135deg, #f8d7da 0%, #f5c6cb 100%);
        padding: 20px;
        border-radius: 10px;
        border: 2px solid #dc3545;
        margin: 20px 0;
    }
    
    .notfound-box h3 {
        color: #721c24;
        margin-top: 0;
    }
    
    /* Score Badge */
    .score-badge {
        display: inline-block;
        padding: 8px 16px;
        border-radius: 25px;
        font-size: 0.95em;
        font-weight: bold;
        margin: 10px 0;
    }
    
    .score-high {
        background: linear-gradient(135deg, #28a745 0%, #1e7e34 100%);
        color: white;
        box-shadow: 0 4px 8px rgba(40,167,69,0.3);
    }
    
    .score-medium {
        background: linear-gradient(135deg, #ffc107 0%, #e0a800 100%);
        color: black;
        box-shadow: 0 4px 8px rgba(255,193,7,0.3);
    }
    
    .score-low {
        background: linear-gradient(135deg, #dc3545 0%, #bd2130 100%);
        color: white;
        box-shadow: 0 4px 8px rgba(220,53,69,0.3);
    }
    
    /* Suggestion Box */
    .suggestion-box {
        background: linear-gradient(135deg, #cfe2ff 0%, #b6d4ff 100%);
        padding: 15px;
        border-radius: 8px;
        border-left: 4px solid #0d6efd;
        margin: 12px 0;
    }
    
    .suggestion-box-title {
        color: #0c5dee;
        font-weight: bold;
        margin-bottom: 10px;
        font-size: 1.05em;
    }
    
    /* Tab styling */
    .tabs-container {
        margin: 30px 0;
    }
    
    /* Answer text */
    .answer-text {
        font-size: 1.05em;
        line-height: 1.8;
        color: #1f1f1f;
        padding: 15px;
        background: rgba(255,255,255,0.8);
        border-radius: 8px;
    }
    
    /* Statistics section */
    .stats-row {
        display: flex;
        gap: 15px;
        margin: 20px 0;
        flex-wrap: wrap;
    }
    
    .stat-box {
        flex: 1;
        min-width: 150px;
        background: white;
        padding: 15px;
        border-radius: 8px;
        text-align: center;
        box-shadow: 0 2px 8px rgba(0,0,0,0.1);
        border-top: 4px solid #1f77b4;
    }
    
    .stat-number {
        font-size: 2.2em;
        font-weight: bold;
        color: #1f77b4;
    }
    
    .stat-label {
        font-size: 0.9em;
        color: #666;
        margin-top: 5px;
    }
    
    /* Search result counter */
    .result-counter {
        background: #e3f2fd;
        padding: 10px 15px;
        border-radius: 6px;
        color: #0d47a1;
        font-weight: bold;
        margin: 15px 0;
    }
    
    /* Database card */
    .db-card {
        background: white;
        padding: 15px;
        border-radius: 8px;
        margin: 10px 0;
        border-left: 4px solid #1f77b4;
        box-shadow: 0 2px 6px rgba(0,0,0,0.08);
    }
    
    .db-question {
        font-weight: bold;
        color: #1f77b4;
        margin-bottom: 8px;
    }
    
    .db-answer {
        color: #333;
        font-size: 0.95em;
        line-height: 1.6;
    }
    
    /* Footer */
    .footer {
        text-align: center;
        padding: 30px;
        color: #666;
        border-top: 2px solid #e0e0e0;
        margin-top: 50px;
        font-size: 0.9em;
    }
    
    /* Input styling */
    .search-input {
        font-size: 1em;
    }
    
    /* Button styling */
    .stButton > button {
        background: linear-gradient(135deg, #1f77b4 0%, #0d47a1 100%);
        color: white;
        font-weight: bold;
        border: none;
        padding: 10px 30px;
        border-radius: 8px;
        cursor: pointer;
        transition: all 0.3s ease;
        box-shadow: 0 4px 12px rgba(31,119,180,0.3);
    }
    
    .stButton > button:hover {
        box-shadow: 0 6px 16px rgba(31,119,180,0.4);
        transform: translateY(-2px);
    }
    
    /* Expander styling */
    .streamlit-expanderHeader {
        background: #f5f7fa;
        border-radius: 6px;
    }
    
    /* Radio button styling */
    .stRadio > label {
        font-weight: 500;
        color: #333;
    }
</style>
""", unsafe_allow_html=True)

try:
    model = load_model()
except Exception as e:
    st.error(f"Gagal memuat model: {e}")
    st.stop()

try:
    dataset = load_dataset()
except Exception as e:
    st.error(f"Gagal memuat dataset: {e}")
    st.stop()

# Ensure dataset has expected columns to avoid KeyError later
if 'deskripsi' not in dataset.columns:
    dataset['deskripsi'] = ''
if 'link' not in dataset.columns:
    dataset['link'] = ''

# SIDEBAR
with st.sidebar:
    st.markdown("---")
    st.markdown("## 🧭 Menu Navigasi")
    page = st.radio(
        "Pilih halaman:",
        ["🔍 Tanya Jawab", "📚 Jelajahi Database", "ℹ️ Tentang Prodi"],
        label_visibility="collapsed"
    )
    
    st.markdown("---")
    st.markdown("""
    ### 📊 Statistik Database
    """)
    col1, col2 = st.columns(2)
    with col1:
        st.metric("Total Q&A", "400", delta="pairs")
    with col2:
        st.metric("Topik", "20", delta="categories")
    
    st.markdown("---")
    st.markdown("""
    ### 📞 Kontak Prodi
    - **Email**: ia@itera.ac.id
    - **Telepon**: (0721) 8030-188
    - **Website**: https://ia.itera.ac.id/
    - **Lokasi**: Gedung D, ITera
    """)

# HEADER
if page != "ℹ️ Tentang Prodi":
    st.markdown("""
    <div class="header-container">
        <h1>❓ Sistem Q&A Prodi</h1>
        <p>Rekayasa Instrumentasi & Automasi</p>
        <p class="subtitle-header">Institut Teknologi Sumatera (ITera)</p>
    </div>
    """, unsafe_allow_html=True)

# PAGE 1: TANYA JAWAB
if page == "🔍 Tanya Jawab":
    st.markdown("""
    <div class="info-card">
        <div class="info-card-title">💡 Cara Menggunakan</div>
        <div class="info-card-content">
        Ketikkan pertanyaan tentang Program Studi Rekayasa Instrumentasi dan Automasi. 
        Sistem akan mencari jawaban paling relevan dari database kami. 
        Jika jawaban tidak sesuai, kami akan menampilkan pertanyaan serupa yang tersedia.
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2 = st.columns([3, 1])
    with col1:
        question = st.text_input(
            'Masukkan pertanyaan Anda:',
            placeholder='Contoh: Berapa jumlah dosen? atau Apa visi prodi?',
            key='main_question'
        )
    with col2:
        search_btn = st.button('🔎 Cari', use_container_width=True)
    
    if search_btn and question.strip():
        # Call model.answer defensively — it may return (answer, score) or (answer, score, deskripsi, link)
        try:
            res = model.answer(question)
        except Exception as e:
            st.error(f"Terjadi kesalahan saat memproses pertanyaan: {e}")
            res = None

        answer = ''
        score = 0.0
        deskripsi = ''
        link = ''

        if isinstance(res, (list, tuple)):
            if len(res) == 4:
                answer, score, deskripsi, link = res
            elif len(res) == 2:
                answer, score = res
            else:
                # fallback: try first two
                try:
                    answer = res[0]
                    score = float(res[1]) if len(res) > 1 else 0.0
                except Exception:
                    answer = str(res)
                    score = 0.0
        elif res is None:
            st.warning('Model tidak mengembalikan hasil.')
        else:
            # single value returned
            answer = str(res)
            score = 0.0

        # ensure numeric score
        try:
            score = float(score)
        except Exception:
            score = 0.0
        
        # Determine status
        if score >= 0.7:
            status = "Sangat Relevan"
            badge_class = "score-high"
            emoji = "✅"
        elif score >= 0.3:
            status = "Cukup Relevan"
            badge_class = "score-medium"
            emoji = "⚠️"
        else:
            status = "Kurang Relevan"
            badge_class = "score-low"
            emoji = "❌"
        
        # Display main answer
        st.markdown(f"""
        <div class="found-box">
        <h3>{emoji} Hasil Pencarian</h3>
        <span class="score-badge {badge_class}">{status} • {score:.1%}</span>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown(f"""
        <div class="answer-text">
        <strong>📌 Jawaban:</strong><br>
        {answer}
        </div>
        """, unsafe_allow_html=True)
        # show description and link (if available)
        if deskripsi:
            st.markdown(f"""
            <div class="info-card">
            <div class="info-card-title">📝 Deskripsi Singkat</div>
            <div class="info-card-content">{deskripsi}</div>
            </div>
            """, unsafe_allow_html=True)
        if link:
            st.markdown(f"[Sumber informasi]({link})", unsafe_allow_html=True)

        st.markdown(f"**Tingkat Kesesuaian:** {score:.1%}")
        
        st.markdown("---")
        # Show similar questions if score is low
        if score < 0.7:
            st.markdown("---")
            st.markdown("### 💡 Pertanyaan Serupa yang Tersedia")
            st.markdown("Kami menemukan pertanyaan-pertanyaan berikut yang mungkin sesuai dengan yang Anda cari:")
            
            from sklearn.metrics.pairwise import cosine_similarity
            import numpy as np
            
            qproc = model._preprocess(question)
            qv = model.vectorizer.transform([qproc])
            sims = cosine_similarity(qv, model.doc_vectors)[0]
            
            top_indices = np.argsort(sims)[-6:-1][::-1]
            
            for i, idx in enumerate(top_indices, 1):
                sim_score = float(sims[idx])
                if sim_score > 0:
                    similar_q = dataset.iloc[idx]['pertanyaan']
                    similar_a = dataset.iloc[idx]['jawaban']
                    similar_desc = dataset.iloc[idx].get('deskripsi', '') if 'deskripsi' in dataset.columns else ''
                    similar_link = dataset.iloc[idx].get('link', '') if 'link' in dataset.columns else ''
                    
                    # Determine badge color for suggestion
                    if sim_score >= 0.7:
                        sug_badge = "score-high"
                        sug_status = "Sangat Sesuai"
                    elif sim_score >= 0.3:
                        sug_badge = "score-medium"
                        sug_status = "Cukup Sesuai"
                    else:
                        sug_badge = "score-low"
                        sug_status = "Kurang Sesuai"
                    
                    with st.expander(f"**{i}. {similar_q}** `{sug_status} ({sim_score:.1%})`"):
                        st.markdown(f"""
                        <div class="answer-text">
                        {similar_a}
                        </div>
                        """, unsafe_allow_html=True)
                        if similar_desc:
                            st.markdown(f"""
                            <div class="info-card">
                            <div class="info-card-title">📝 Deskripsi</div>
                            <div class="info-card-content">{similar_desc}</div>
                            </div>
                            """, unsafe_allow_html=True)
                        if similar_link:
                            st.markdown(f"[Sumber]({similar_link})", unsafe_allow_html=True)

# PAGE 2: JELAJAHI DATABASE
elif page == "📚 Jelajahi Database":
    st.markdown("""
    <div class="info-card">
        <div class="info-card-title">📚 Jelajahi Semua Pertanyaan & Jawaban</div>
        <div class="info-card-content">
        Gunakan fitur pencarian dan penyaringan di bawah untuk menemukan informasi spesifik 
        tentang Program Studi Rekayasa Instrumentasi dan Automasi.
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # Search and filter controls
    col1, col2, col3 = st.columns([2, 2, 1])
    
    with col1:
        search_term = st.text_input(
            '🔍 Cari pertanyaan:',
            placeholder='Ketik kata kunci...'
        )
    
    with col2:
        sort_option = st.selectbox(
            '📊 Urutkan berdasarkan:',
            ['Sesuai pencarian', 'Terbaru', 'Abjad']
        )
    
    with col3:
        entries_per_page = st.selectbox(
            '📋 Per halaman:',
            [10, 20, 50, 100]
        )
    
    # Filter
    if search_term.strip():
        filtered_df = dataset[
            dataset['pertanyaan'].str.contains(search_term, case=False, na=False) |
            dataset['jawaban'].str.contains(search_term, case=False, na=False)
        ].copy()
    else:
        filtered_df = dataset.copy()
    
    # Sort
    if sort_option == 'Abjad':
        filtered_df = filtered_df.sort_values('pertanyaan')
    elif sort_option == 'Terbaru':
        filtered_df = filtered_df.reset_index(drop=True)
        filtered_df = filtered_df.iloc[::-1]
    
    # Display stats
    st.markdown(f"""
    <div class="result-counter">
    ✓ Ditemukan: <strong>{len(filtered_df)}</strong> dari <strong>{len(dataset)}</strong> pertanyaan
    </div>
    """, unsafe_allow_html=True)
    
    # Pagination
    total_pages = max(1, (len(filtered_df) - 1) // entries_per_page + 1)
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:
        page_num = st.number_input(
            'Halaman:',
            min_value=1,
            max_value=total_pages,
            value=1
        )
    
    start_idx = (page_num - 1) * entries_per_page
    end_idx = start_idx + entries_per_page
    display_df = filtered_df.iloc[start_idx:end_idx]
    
    # Display Q&A pairs
    for idx, row in display_df.iterrows():
        with st.expander(f"**Q:** {row['pertanyaan']}", expanded=False):
            st.markdown(f"""
            <div class="answer-text">
            <strong>📌 Jawaban:</strong><br>
            {row['jawaban']}
            </div>
            """, unsafe_allow_html=True)
            # show description and link if available
            if 'deskripsi' in row and pd.notna(row['deskripsi']):
                st.markdown(f"""
                <div class="info-card">
                <div class="info-card-title">📝 Deskripsi</div>
                <div class="info-card-content">{row['deskripsi']}</div>
                </div>
                """, unsafe_allow_html=True)
            if 'link' in row and pd.notna(row['link']):
                st.markdown(f"[Sumber]({row['link']})", unsafe_allow_html=True)
    
    st.markdown("---")
    st.markdown(f"Menampilkan **{start_idx + 1}-{min(end_idx, len(filtered_df))}** dari **{len(filtered_df)}** hasil | Halaman **{page_num}/{total_pages}**")

# PAGE 3: TENTANG PRODI
elif page == "ℹ️ Tentang Prodi":
    st.markdown("""
    <div class="header-container">
        <h1>🎓 Program Studi Rekayasa Instrumentasi & Automasi</h1>
        <p class="subtitle-header">Institut Teknologi Sumatera (ITera)</p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Key Information Cards
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        <div class="info-card">
        <div class="info-card-title">🎯 Visi Program Studi</div>
        <div class="info-card-content">
        Menjadi Program Studi Rekayasa Instrumentasi dan Automasi yang unggul, inovatif, solutif 
        dan diakui baik secara nasional maupun internasional serta menjadi inspirasi dalam ilmu 
        pengetahuan dan teknologi rekayasa Instrumentasi dan Automasi yang mampu meningkatkan 
        kesejahteraan bangsa Indonesia dengan memberdayakan potensi wilayah di Sumatera dan Indonesia.
        </div>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div class="info-card">
        <div class="info-card-title">📊 Data Akademik</div>
        <div class="info-card-content">
        <strong>Dosen:</strong> 13 Orang<br>
        <strong>Mata Kuliah:</strong> 60 Mata Kuliah<br>
        <strong>Beban SKS:</strong> 144 SKS<br>
        <strong>Mahasiswa Aktif:</strong> 83 Mahasiswa
        </div>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="info-card">
        <div class="info-card-title">🚀 Misi Program Studi</div>
        <div class="info-card-content">
        Melaksanakan pendidikan, penelitian, dan pengabdian kepada masyarakat dalam bidang 
        rekayasa instrumentasi dan automasi untuk menghasilkan lulusan yang kompeten dan 
        berdaya saing serta mendukung perkembangan industri 4.0 di Indonesia.
        </div>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div class="info-card">
        <div class="info-card-title">📍 Lokasi & Kontak</div>
        <div class="info-card-content">
        <strong>Alamat:</strong> Jalan Terusan Ryacudu, Desa Wayhuwi, 
        Kecamatan Jati Agung, Lampung Selatan<br><br>
        <strong>Email:</strong> ia@itera.ac.id<br>
        <strong>Telepon:</strong> (0721) 8030-188<br>
        <strong>Website:</strong> https://ia.itera.ac.id/
        </div>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Statistics
    st.markdown("### 📈 Statistik Program Studi")
    stat_col1, stat_col2, stat_col3, stat_col4 = st.columns(4)
    
    with stat_col1:
        st.markdown("""
        <div class="stat-box">
        <div class="stat-number">13</div>
        <div class="stat-label">👨‍🏫 Dosen</div>
        </div>
        """, unsafe_allow_html=True)
    
    with stat_col2:
        st.markdown("""
        <div class="stat-box">
        <div class="stat-number">60</div>
        <div class="stat-label">📚 Mata Kuliah</div>
        </div>
        """, unsafe_allow_html=True)
    
    with stat_col3:
        st.markdown("""
        <div class="stat-box">
        <div class="stat-number">144</div>
        <div class="stat-label">🎓 Beban SKS</div>
        </div>
        """, unsafe_allow_html=True)
    
    with stat_col4:
        st.markdown("""
        <div class="stat-box">
        <div class="stat-number">83</div>
        <div class="stat-label">👥 Mahasiswa</div>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Key Features
    st.markdown("### ✨ Keunggulan Program Studi")
    
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("""
        <div class="info-card">
        <div class="info-card-title">🏭 Fokus Industri 4.0</div>
        <div class="info-card-content">
        Program dirancang khusus untuk memenuhi kebutuhan Era Industri 4.0 dengan fokus 
        pada otomasi, robotika, dan sistem cerdas.
        </div>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div class="info-card">
        <div class="info-card-title">🔬 Laboratorium Lengkap</div>
        <div class="info-card-content">
        Fasilitas praktikum modern dengan dukungan UPT Laboratorium Terpadu untuk instrumentasi, 
        kontrol, robotika, dan elektronik.
        </div>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="info-card">
        <div class="info-card-title">🤝 Kerja Sama Industri</div>
        <div class="info-card-content">
        Kolaborasi erat dengan industri untuk magang, penelitian terapan, dan pengembangan 
        kompetensi praktis mahasiswa.
        </div>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div class="info-card">
        <div class="info-card-title">🎯 Prospek Karir</div>
        <div class="info-card-content">
        Lulusan siap bekerja di bidang otomasi industri, robotika, instrumentasi, kontrol proses, 
        embedded systems, IoT, dan sektor manufaktur.
        </div>
        </div>
        """, unsafe_allow_html=True)

# FOOTER
st.markdown("""
<div class="footer">
<p>
🎓 <strong>Sistem Q&A Prodi Rekayasa Instrumentasi & Automasi ITera</strong><br>
Powered by NLP • TF-IDF • Cosine Similarity<br>
© 2025 Institut Teknologi Sumatera | 
<a href="https://ia.itera.ac.id/" target="_blank">Website Resmi</a>
</p>
</div>
""", unsafe_allow_html=True)


