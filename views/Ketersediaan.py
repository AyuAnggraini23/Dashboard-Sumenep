import streamlit as st
import plotly.express as px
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
    <h1>Ketersediaan Pendidikan</h1>
    <h3>Analisis ketersediaan fasilitas pendidikan di Kabupaten Sumenep</h3>
    </div>

    </div>
    """, unsafe_allow_html=True)

    fig = px.bar(
        df,
        x="Kecamatan",
        y="Skor_Ketersediaan",
        color="Status_Wilayah",
        color_discrete_sequence=["#2E7D32", "#66BB6A"]
    )

    fig.update_layout(
        plot_bgcolor="white",
        paper_bgcolor="white",
        height=500
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

