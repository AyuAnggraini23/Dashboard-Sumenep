import streamlit as st

from utils.style import page_header
import base64
import os

def get_base64(file):
     with open(file, "rb") as f:
         return base64.b64encode(f.read()).decode()

def show(df):

    img = get_base64("assets/Background pages.jpg")   # ganti dengan nama fotomu    

    top_left, top_right = st.columns([8,1])
    with top_right:
        st.image("assets/unesa.jpg", width=100)

    # ==========================
    # HEADER
    # ==========================
    
    st.markdown(f"""
    <style>
                
    .hero {{
        position: relative;
        width: 100%;
        height: 320px;
        overflow: hidden;
        border-radius: 20px;
        margin-bottom:25px;
    }}

    .hero img {{
        width:100%;
        height:320px;
        object-fit:cover;
        filter:brightness(45%);
    }}

    .hero-text {{
        position:absolute;
        top:50%;
        left:50%;
        transform:translate(-50%,-50%);
        text-align:center;
        color:white;
    }}

    .hero-text h1 {{
        font-size:42px;
        margin-bottom:10px;
    }}

    .hero-text h3 {{
        font-size:22px;
        font-weight:400;
    }}

    </style>

    <div class="hero">

    <img src="data:image/jpeg;base64,{img}">

    <div class="hero-text">
    <h1>Informasi Dashboard Ketimpangan Pendidikan</h1>
    </div>

    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
### Dashboard Analisis Ketimpangan Akses Pendidikan Kabupaten Sumenep

Dashboard ini dikembangkan sebagai bagian dari kegiatan magang di **BRIDA Provinsi Jawa Timur** bekerja sama dengan **Universitas Negeri Surabaya (UNESA)**.

### Tujuan
Menganalisis ketimpangan akses pendidikan antar kecamatan berdasarkan:

- Skor Ketersediaan Pendidikan
- Skor Hambatan Geografis
- Nilai Prioritas Intervensi

### Metode

- Entropy Weight Method (EWM)
- TOPSIS
- Visualisasi Dashboard Interaktif

---

**Pengembang**

Mahasiswa Sains Data  
Universitas Negeri Surabaya (UNESA)
""")
    
