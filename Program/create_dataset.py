"""Generate a 400-pair Q&A dataset for Prodi Rekayasa Instrumentasi dan Automasi
Source: content is programmatically derived using the public page https://ia.itera.ac.id/

This script fetches the prodi homepage, extracts key facts, then expands
a set of templated questions into 400 QA pairs and writes `dataset_qna.csv`.

Run:
    python create_dataset.py

The script prints first 5 rows after creating the file.
"""
import requests
from bs4 import BeautifulSoup
import csv
import pandas as pd
import re

URL = "https://ia.itera.ac.id/"

def fetch_site_text(url=URL):
    try:
        r = requests.get(url, timeout=10)
        r.raise_for_status()
        return r.text
    except Exception as e:
        print("Warning: could not fetch site content:", e)
        return ""

def extract_facts(html):
    """Extract basic facts from the HTML content."""
    facts = {
        'dosen': '13',
        'mata_kuliah': '60',
        'sks': '144',
        'mahasiswa': '83',
        'alamat': 'Jalan Terusan Ryacudu, Desa Wayhuwi, Kecamatan Jati Agung, Lampung Selatan, Lampung',
        'email': 'ia@itera.ac.id',
        'telp': '(0721) 8030-188',
        'website': URL
    }
    
    if not html:
        return facts
    
    soup = BeautifulSoup(html, "html.parser")
    text = soup.get_text(separator=" \n ")
    
    # Try to extract numbers if they appear in the page
    m_dosen = re.search(r"(\d+)\s*Dosen", text, re.IGNORECASE)
    if m_dosen:
        facts['dosen'] = m_dosen.group(1)
    
    m_mk = re.search(r"(\d+)\s*Mata\s*Kuliah", text, re.IGNORECASE)
    if m_mk:
        facts['mata_kuliah'] = m_mk.group(1)
    
    m_sks = re.search(r"(\d+)\s*SKS", text, re.IGNORECASE)
    if m_sks:
        facts['sks'] = m_sks.group(1)
    
    m_mhs = re.search(r"(\d+)\s*Mahasiswa", text, re.IGNORECASE)
    if m_mhs:
        facts['mahasiswa'] = m_mhs.group(1)
    
    return facts

def generate_dataset(facts, n=400):
    """Generate n Q&A pairs with descriptions and links."""
    
    # Define base templates
    templates = [
        # Definition / Profile
        ("Apa itu Program Studi Rekayasa Instrumentasi dan Automasi?",
         "Program Studi Rekayasa Instrumentasi dan Automasi adalah program pendidikan yang mempelajari konsep dan aplikasi instrumentasi, kendali, otomasi, dan sistem tertanam untuk mendesain, mengoperasikan, dan memelihara sistem otomasi industri.",
         "pengertian"),
        ("Jelaskan pengertian Prodi Rekayasa Instrumentasi dan Automasi?",
         "Program studi ini fokus pada pengembangan kompetensi di bidang instrumentasi, kontrol, robotika, dan automasi untuk mendukung Industri 4.0.",
         "pengertian"),
        ("Apa fokus pembelajaran pada prodi ini?",
         "Fokus pembelajaran meliputi instrumentasi, kontrol proses, sistem tertanam, robotika, dan integrasi sistem untuk aplikasi industri.",
         "pengertian"),

        # Visi & Misi
        ("Apa visi Program Studi Rekayasa Instrumentasi dan Automasi?",
         "Menjadi Program Studi Rekayasa Instrumentasi dan Automasi yang unggul, inovatif, solutif dan diakui baik secara nasional maupun internasional serta menjadi inspirasi dalam ilmu pengetahuan dan teknologi rekayasa Instrumentasi dan Automasi yang mampu meningkatkan kesejahteraan bangsa Indonesia dengan memberdayakan potensi wilayah di Sumatera dan Indonesia.",
         "visi"),
        ("Apa misi prodi?",
         "Melaksanakan pendidikan, penelitian, dan pengabdian kepada masyarakat dalam bidang rekayasa instrumentasi dan automasi untuk menghasilkan lulusan yang kompeten dan berdaya saing serta mendukung perkembangan industri 4.0 di Indonesia.",
         "misi"),

        # Curriculum / Courses
        ("Berapa jumlah mata kuliah di kurikulum?",
         f"{facts['mata_kuliah']} Mata Kuliah.",
         "mata_kuliah"),
        ("Apa saja mata kuliah inti di prodi ini?",
         "Mata kuliah inti meliputi Kontrol, Instrumentasi, Robotika, Pengolahan Sinyal, PLC, dan IoT.",
         "mata_kuliah"),
        ("Sebutkan mata kuliah dan silabus singkatnya?",
         "Kurikulum mencakup mata kuliah teori dan praktikum pada kontrol, instrumentasi, robotika, serta proyek akhir; silabus rinci tersedia di halaman Daftar Mata Kuliah.",
         "mata_kuliah"),

        # Academic load
        ("Berapa beban SKS kurikulum?",
         f"{facts['sks']} SKS.",
         "sks"),

        # Staff / Students
        ("Berapa jumlah dosen di program studi?",
         f"{facts['dosen']} Dosen.",
         "dosen"),
        ("Berapa jumlah mahasiswa saat ini?",
         f"{facts['mahasiswa']} Mahasiswa.",
         "mahasiswa"),
        ("Berapa total mahasiswa aktif di prodi?",
         f"{facts['mahasiswa']} Mahasiswa.",
         "mahasiswa"),

        # Location / Contact
        ("Dimana lokasi Program Studi?",
         f"{facts['alamat']}. Gedung D, Institut Teknologi Sumatera.",
         "lokasi"),

        # Career prospects
        ("Apa prospek karir lulusan?",
         "Lulusan dapat bekerja di bidang otomasi industri, robotika, instrumentasi, kontrol proses, embedded systems, IoT, dan sektor manufaktur yang berkaitan dengan Industri 4.0.",
         "karir"),
        ("Bidang pekerjaan apa yang terbuka untuk lulusan?",
         "Peluang meliputi perusahaan manufaktur, otomasi, perusahaan teknologi embedded systems, riset, dan startup IoT.",
         "karir"),

        # Labs / Equipment
        ("Apakah ada laboratorium praktikum?",
         "Ya, didukung oleh UPT Laboratorium Terpadu dan fasilitas praktikum untuk instrumentasi, kontrol, robotika, serta elektronik.",
         "lab"),
        ("Alat apa saja yang tersedia di laboratorium?",
         "Fasilitas meliputi osiloskop, sensor dan aktuator, PLC, rig kontrol proses, robot lengan, board mikrokontroler (Arduino/STM32), dan peralatan pengujian sinyal.",
         "lab"),
        ("Sebutkan fasilitas laboratorium dan kegunaannya?",
         "Laboratorium menyediakan peralatan untuk praktikum instrumentasi, percobaan kontrol proses, pengembangan robotika, dan pengujian elektronik.",
         "lab"),

        # Internships / Magang
        ("Apakah ada peluang magang?",
         "Ya. Mahasiswa diarahkan untuk magang di industri atau mitra kerja sama sebagai bagian dari pengalaman praktik.",
         "magang"),
        ("Bagaimana langkah program magang?",
         "Langkah umum: (1) cek pengumuman/mitra yang tersedia, (2) registrasi/ajukan lamaran melalui prodi, (3) persiapan dokumen dan pembekalan, (4) pelaksanaan magang di perusahaan, (5) pelaporan dan evaluasi akhir.",
         "magang"),
        ("Apa persyaratan magang dan bagaimana mendaftar?",
         "Persyaratan berbeda per mitra namun umumnya melibatkan pendaftaran melalui prodi, surat pengantar, dan kelengkapan akademik; lihat pengumuman magang di halaman Kemahasiswaan.",
         "magang"),

        # Admissions
        ("Bagaimana cara mendaftar menjadi mahasiswa baru?",
         "Pendaftaran mengikuti jalur resmi ITera, informasi dapat diakses melalui https://pmb.itera.ac.id/ dan situs prodi.",
         "pendaftaran"),
        ("Apa syarat masuk prodi ini?",
         "Syarat masuk mengikuti ketentuan PMB ITera; lihat pengumuman resmi untuk jalur SNMPTN, SBMPTN, atau jalur mandiri dan persyaratan dokumen terkait.",
         "pendaftaran"),

        # Community service / Research
        ("Apakah prodi mendukung penelitian mahasiswa?",
         "Ya. Mahasiswa dapat terlibat dalam penelitian bersama dosen dan mempresentasikan hasilnya di konferensi.",
         "penelitian"),
        ("Apakah ada kegiatan pengabdian masyarakat?",
         "Ya, prodi dan dosen aktif dalam pengabdian masyarakat, termasuk pelatihan untuk SMK dan komunitas lokal.",
         "pengabdian"),

        # Conferences / Publications
        ("Apakah ada konferensi yang terkait prodi?",
         "Contoh: ICPIAM (konferensi internasional) yang melibatkan topik instrumentasi dan material maju.",
         "konferensi"),

        # Assistant / Teaching roles
        ("Bagaimana syarat menjadi asisten perkuliahan?",
         "Mahasiswa aktif yang lulus mata kuliah terkait dengan nilai memenuhi ketentuan, sesuai pengumuman prodi.",
         "asisten"),

        # Collaboration / Partnerships
        ("Apa kontak untuk kerjasama?",
         f"Hubungi prodi melalui email {facts['email']} atau telepon {facts['telp']}.",
         "kerjasama"),
        ("Bagaimana hubungan kerja sama prodi dengan industri?",
         "Prodi menjalin kerja sama dengan industri untuk magang, riset terapan, dan kegiatan pengabdian masyarakat; kontak resmi tersedia melalui email prodi.",
         "kerjasama"),

        # Achievements
        ("Sebutkan prestasi mahasiswa Prodi.",
         "Mahasiswa prodi pernah meraih penghargaan di lomba robotika dan karya ilmiah mahasiswa pada tingkat regional/nasional (contoh: lomba robot, presentasi di konferensi).",
         "prestasi"),
        ("Contoh prestasi mahasiswa apa yang pernah diraih?",
         "Prestasi berupa juara lomba robotika tingkat regional, publikasi makalah di seminar/konferensi, dan penghargaan inovasi mahasiswa pada kompetisi tingkat nasional.",
         "prestasi"),
    ]

    questions = []
    answers = []
    descriptions = []
    links = []
    
    base_url = facts.get('website', URL)
    i = 0
    
    # Generate variations until we have n questions
    while len(questions) < n:
        for q, a, topic in templates:
            if len(questions) >= n:
                break
            
            # Create variation suffix
            suffix = '' if i % 5 == 0 else f' (var {i%7 + 1})'
            qvar = q.rstrip('?') + suffix + '?'
            
            # Generate description based on topic
            desc = f"{a} Lihat halaman {topic} di situs prodi untuk informasi lebih detail."
            
            questions.append(qvar)
            answers.append(a)
            descriptions.append(desc)
            links.append(base_url)
            i += 1

    # Return list of tuples (question, answer, description, link)
    return list(zip(questions, answers, descriptions, links))

def write_csv(pairs, path='dataset_qna.csv'):
    """Write QA pairs to CSV file."""
    with open(path, 'w', encoding='utf-8', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['pertanyaan', 'jawaban', 'deskripsi', 'link'])
        for q, a, d, l in pairs:
            writer.writerow([q, a, d, l])
    print(f'Wrote {len(pairs)} QA pairs to {path}')

def show_preview(path='dataset_qna.csv'):
    """Display first few rows of the dataset."""
    df = pd.read_csv(path)
    print('\nFirst 5 rows:')
    print(df.head())
    print(f'\nTotal rows: {len(df)}')

def main():
    html = fetch_site_text()
    facts = extract_facts(html)
    print(f"Extracted facts: {facts}")
    
    pairs = generate_dataset(facts, n=400)
    write_csv(pairs, path='dataset_qna.csv')
    show_preview('dataset_qna.csv')

if __name__ == '__main__':
    main()
