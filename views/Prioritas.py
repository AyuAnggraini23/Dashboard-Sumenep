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
    <h1>Prioritas Intervensi</h1>
    <h3>Rekomendasi Wilayah Prioritas</h3>
    </div>

    </div>
    """, unsafe_allow_html=True)


    df = df.sort_values("Prioritas", ascending=False)

    fig = px.bar(
        df,
        x="Kecamatan",
        y="Prioritas",
        color="Prioritas",
        color_continuous_scale="Reds"
    )

    fig.update_layout(
        plot_bgcolor="white",
        paper_bgcolor="white",
        height=500,
        coloraxis_showscale=False
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.markdown("### Top 10 Prioritas")

    st.dataframe(
        df[
            [
                "Kecamatan",
                "Status_Wilayah",
                "Prioritas"
            ]
        ].head(10),
        use_container_width=True,
        hide_index=True
    )

