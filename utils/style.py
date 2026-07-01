import streamlit as st

def page_header(title, subtitle="", image_path=""):

    st.image(image_path, use_container_width=True)

    st.markdown(f"""
    <div style="
        margin-top:-170px;
        height:170px;
        display:flex;
        flex-direction:column;
        justify-content:center;
        align-items:center;
        text-align:center;
    ">
        <h1 style="
            color:white;
            font-size:42px;
            text-shadow:2px 2px 8px black;
            margin-bottom:5px;
        ">
            {title}
        </h1>

        <h4 style="
            color:white;
            text-shadow:2px 2px 8px black;
        ">
            {subtitle}
        </h4>
    </div>
    """, unsafe_allow_html=True)