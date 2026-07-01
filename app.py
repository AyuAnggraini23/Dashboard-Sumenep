import streamlit as st
import pandas as pd

# ==========================
# CONFIG
# ==========================
st.set_page_config(
    page_title="Dashboard Ketimpangan Pendidikan",
    page_icon="📊",
    layout="wide"
)

# ==========================
# LOAD DATA
# ==========================
# @st.cache_data
# @st.cache_data
def load_data():

    df = pd.read_csv("data_final.csv", sep=",")

    df["Prioritas"] = df["Prioritas"].fillna(0)
    df["Skor_Ketersediaan"] = df["Skor_Ketersediaan"].fillna(0)
    df["Skor_Hambatan"] = df["Skor_Hambatan"].fillna(0)

    return df
df = load_data()

# ==========================
# SIDEBAR
# ==========================
with st.sidebar:

    st.image("assets/brida.jpeg", width=180)

    st.markdown("## BRIDA")
    st.caption("Provinsi Jawa Timur")

    st.divider()

    menu = st.radio(
        "",
        [
            "Beranda",
            "Ketersediaan",
            "Hambatan",
            "Prioritas",
            "Tentang"
        ]
    )

    st.divider()

    status_filter = st.selectbox(
        "Status Wilayah",
        ["Semua"] + sorted(df["Status_Wilayah"].unique())
    )

    # Kecamatan menyesuaikan Status Wilayah
    if status_filter == "Semua":
        daftar_kecamatan = sorted(df["Kecamatan"].unique())
    else:
        daftar_kecamatan = sorted(
            df[df["Status_Wilayah"] == status_filter]["Kecamatan"].unique()
        )

    kecamatan_filter = st.selectbox(
        "Kecamatan",
        ["Semua"] + daftar_kecamatan
    )

# ==========================
# FILTER DATA
# ==========================
df_filter = df.copy()

if status_filter != "Semua":
    df_filter = df_filter[df_filter["Status_Wilayah"] == status_filter]

if kecamatan_filter != "Semua":
    df_filter = df_filter[df_filter["Kecamatan"] == kecamatan_filter]

# ==========================
# HALAMAN
# ==========================

if menu == "Beranda":
    from views.Beranda import show
    show(df_filter)

elif menu == "Ketersediaan":
    from views.Ketersediaan import show
    show(df_filter)

elif menu == "Hambatan":
    from views.Hambatan import show
    show(df_filter)

elif menu == "Prioritas":
    from views.Prioritas import show
    show(df_filter)

elif menu == "Tentang":
    from views.Tentang import show
    show(df_filter)