import streamlit as st
import plotly.express as px
import base64
import os

def get_base64(file):
     with open(file, "rb") as f:
         return base64.b64encode(f.read()).decode()

def show(df):

    img = get_base64("assets/header.jpg")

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
    <h1>Dashboard Ketimpangan Akses Pendidikan</h1>
    <h3>Kabupaten Sumenep | BRIDA x UNESA</h3>
    </div>

    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("""
    <style>
                
    .kpi-card{
    background:white;
    border-left:6px solid #1976D2;
    border-radius:15px;
    padding:20px;
    min-height:180px;
    box-shadow:0 4px 12px rgba(0,0,0,.12);

    display:flex;
    flex-direction:column;
    justify-content:center;
    align-items:center;
    }

    .kpi-title{
        color:#777;
        font-size:20px;
        font-weight:600;
    }

    .kpi-value{
        font-size:44px;
        font-weight:bold;
        color:#222;
    }

    .kpi-icon{
        font-size:35px;
    }
                
    .kpi-prioritas{
    font-size:28px;
    font-weight:bold;
    color:#000000;
    letter-spacing:1px;
    }
                
    </style>
    """, unsafe_allow_html=True)

    # ==========================
    # KPI
    # ==========================

    total_kecamatan = df["Kecamatan"].nunique()

    total_daratan = (
        df["Status_Wilayah"]
        .str.lower()
        .eq("daratan")
        .sum()
    )

    total_kepulauan = (
        df["Status_Wilayah"]
        .str.lower()
        .eq("kepulauan")
        .sum()
    )

    prioritas_tertinggi = (
        df.sort_values("Prioritas", ascending=False)
        .iloc[0]["Kecamatan"]
    )

    kpi1, kpi2, kpi3, kpi4 = st.columns(4)

    with kpi1:
        st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-icon">🏘️</div>
            <div class="kpi-title">Total Kecamatan</div>
            <div class="kpi-value">{total_kecamatan}</div>
        </div>
        """, unsafe_allow_html=True)

    with kpi2:
        st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-icon">🌳</div>
            <div class="kpi-title">Daratan</div>
            <div class="kpi-value">{total_daratan}</div>
        </div>
        """, unsafe_allow_html=True)

    with kpi3:
        st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-icon">🏝️</div>
            <div class="kpi-title">Kepulauan</div>
            <div class="kpi-value">{total_kepulauan}</div>
        </div>
        """, unsafe_allow_html=True)

    with kpi4:
        st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-icon">🎯</div>
            <div class="kpi-title">Prioritas Tertinggi</div>
            <div class="kpi-prioritas">{prioritas_tertinggi.upper()}</div>
        </div>
        """, unsafe_allow_html=True)
    

    st.divider()

    # ==========================
    # RINGKASAN
    # ==========================

    rata_ketersediaan = df["Skor_Ketersediaan"].mean()
    rata_hambatan = df["Skor_Hambatan"].mean()

    st.info(f"""
###  Ringkasan Analisis

- Rata-rata **Skor Ketersediaan** : **{rata_ketersediaan:.3f}**
- Rata-rata **Skor Hambatan** : **{rata_hambatan:.3f}**

Dashboard ini menampilkan hasil analisis ketimpangan akses pendidikan
Kabupaten Sumenep berdasarkan indikator ketersediaan pendidikan,
hambatan geografis, serta prioritas intervensi.
""")

    st.divider()

    # ==========================
    # INSIGHT
    # ==========================

    st.subheader("Insight Utama")

    insight1, insight2 = st.columns(2)

    with insight1:

        st.success(f"""
### Ketersediaan Pendidikan

Rata-rata skor ketersediaan pendidikan sebesar **{rata_ketersediaan:.3f}**.

Semakin tinggi skor menunjukkan bahwa kecamatan memiliki
akses pendidikan yang semakin baik berdasarkan indikator
yang digunakan.
""")

    with insight2:

        st.warning(f"""
### Hambatan Geografis

Rata-rata skor hambatan geografis sebesar **{rata_hambatan:.3f}**.

Semakin tinggi nilai hambatan menunjukkan bahwa wilayah
lebih sulit dijangkau sehingga memerlukan perhatian
lebih besar dalam pemerataan layanan pendidikan.
""")

    st.divider()

    # ==========================
    # VISUALISASI
    # ==========================

    st.subheader("Visualisasi Data")

    col1, col2 = st.columns(2)

    with col1:

        fig1 = px.bar(
            df,
            x="Kecamatan",
            y="Skor_Ketersediaan",
            color="Status_Wilayah",
            color_discrete_sequence=["#2E7D32", "#81C784"]
        )

        fig1.update_layout(
            title="Skor Ketersediaan Pendidikan",
            plot_bgcolor="white",
            paper_bgcolor="white",
            xaxis_title="Kecamatan",
            yaxis_title="Skor",
            height=470
        )

        st.plotly_chart(fig1, use_container_width=True)

    with col2:

        fig2 = px.bar(
            df,
            x="Kecamatan",
            y="Skor_Hambatan",
            color="Status_Wilayah",
            color_discrete_sequence=["#EF5350", "#FF8A65"]
        )

        fig2.update_layout(
            title="Skor Hambatan Geografis",
            plot_bgcolor="white",
            paper_bgcolor="white",
            xaxis_title="Kecamatan",
            yaxis_title="Skor",
            height=470
        )

        st.plotly_chart(fig2, use_container_width=True)

    st.divider()

    # ==========================
    # SCATTER PLOT
    # ==========================

    st.subheader("Hubungan Ketersediaan dan Hambatan")

    fig3 = px.scatter(
        df,
        x="Skor_Ketersediaan",
        y="Skor_Hambatan",
        color="Status_Wilayah",
        size="Prioritas",
        hover_name="Kecamatan",
        color_discrete_sequence=["#1E88E5", "#43A047"]
    )

    fig3.update_layout(
        plot_bgcolor="white",
        paper_bgcolor="white",
        xaxis_title="Skor Ketersediaan",
        yaxis_title="Skor Hambatan",
        height=550
    )

    st.plotly_chart(fig3, use_container_width=True)

    st.divider()

    # ==========================
    # TOP PRIORITAS
    # ==========================

    st.subheader("10 Kecamatan Prioritas")

    top10 = (
        df.sort_values("Prioritas", ascending=False)
        [["Kecamatan",
          "Status_Wilayah",
          "Skor_Ketersediaan",
          "Skor_Hambatan",
          "Prioritas"]]
        .head(10)
    )

    st.dataframe(
        top10,
        use_container_width=True,
        hide_index=True
    )

    st.divider()

    # ==========================
    # KESIMPULAN
    # ==========================

    tertinggi = df.sort_values(
        "Prioritas",
        ascending=False
    ).iloc[0]

    st.success(f"""
### Kesimpulan Analisis

Berdasarkan hasil analisis, rata-rata **Skor Ketersediaan**
sebesar **{rata_ketersediaan:.3f}**, sedangkan rata-rata
**Skor Hambatan** sebesar **{rata_hambatan:.3f}**.

Kecamatan dengan **prioritas intervensi tertinggi**
adalah **{tertinggi['Kecamatan']}** sehingga menjadi
wilayah yang paling direkomendasikan untuk mendapatkan
perhatian dalam pemerataan akses pendidikan.

Dashboard ini dapat digunakan sebagai dasar pendukung
pengambilan keputusan dalam penyusunan kebijakan
pendidikan Kabupaten Sumenep.
""")