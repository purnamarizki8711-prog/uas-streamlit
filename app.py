import streamlit as st
import pandas as pd

# ================= CONFIG =================
st.set_page_config(
    page_title="Deteksi COVID-19",
    page_icon="🦠",
    layout="centered"
)

# ================= SIDEBAR =================
st.sidebar.title("📌 Informasi Aplikasi")
st.sidebar.info(
    """
    **Aplikasi Deteksi Gejala COVID-19**  
    Menggunakan pendekatan  
    **Decision Tree berbasis Rule**.

    ⚠️ Hasil bersifat *prediksi awal*,  
    bukan diagnosis medis resmi.
    """
)

st.sidebar.markdown("---")
st.sidebar.write("👨‍🎓 **UAS Struktur Data**")
st.sidebar.write("📚 umar - 20211310009")

# ================= HEADER =================
st.markdown(
    """
    <h1 style='text-align: center; color: #e63946;'>
        🦠 Deteksi Gejala COVID-19
    </h1>
    <p style='text-align: center; font-size:16px;'>
        Sistem Pendukung Keputusan berbasis <b>Decision Tree</b>
    </p>
    """,
    unsafe_allow_html=True
)

st.markdown("---")

# ================= FORM INPUT =================
st.subheader("📝 Input Gejala Pasien")

with st.form("form_diagnosa"):
    col1, col2 = st.columns(2)

    with col1:
        demam = st.selectbox("🌡️ Demam", ["Tidak", "Ya"])
        batuk = st.selectbox("🤧 Batuk", ["Tidak", "Ya"])

    with col2:
        sesak = st.selectbox("😮‍💨 Sesak Nafas", ["Tidak", "Ya"])
        penciuman = st.selectbox("👃 Kehilangan Penciuman", ["Tidak", "Ya"])

    submit = st.form_submit_button("🔍 Diagnosa Sekarang")

# ================= LOGIKA DECISION TREE =================
def to_binary(x):
    return 1 if x == "Ya" else 0

if submit:
    jumlah_ya = sum([
        to_binary(demam),
        to_binary(batuk),
        to_binary(sesak),
        to_binary(penciuman)
    ])

    st.markdown("---")
    st.subheader("📊 Hasil Diagnosa")

    if jumlah_ya == 0:
        st.success("🟢 **Sehat**")
        st.write("Tidak ditemukan gejala penyakit.")
    elif jumlah_ya == 1:
        st.info("🟡 **Gejala Flu Biasa**")
        st.write("Disarankan istirahat dan pantau kondisi.")
    elif jumlah_ya == 2:
        st.warning("🟠 **Flu**")
        st.write("Istirahat cukup dan konsumsi obat sesuai anjuran.")
    elif jumlah_ya == 3:
        st.warning("🟠 **Flu**")
        st.write("Gejala cukup kuat, perhatikan kondisi kesehatan.")
    else:  # jumlah_ya == 4
        st.error("🔴 **Terindikasi COVID-19**")
        st.write("Segera lakukan tes Antigen / PCR dan konsultasi dokter.")

# ================= FOOTER =================
st.markdown("---")
st.caption(
    "© 2026 | Aplikasi Deteksi COVID-19 | "
    "Decision Tree (Rule-Based) | Streamlit"
)
