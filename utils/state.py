import streamlit as st

def get_filters(df):
    with st.sidebar:
        st.markdown("## 🔎 FILTER DATA")

        status_filter = st.selectbox(
            "Status Wilayah",
            ["Semua"] + list(df["Status_Wilayah"].unique())
        )

        kecamatan_filter = st.selectbox(
            "Pilih Kecamatan",
            ["Semua"] + list(df["Kecamatan"].unique())
        )

    return status_filter, kecamatan_filter