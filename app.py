import streamlit as st

def cek_nilai(nilai):
    """Fungsi untuk menentukan nilai huruf berdasarkan input."""
    
    # Cek nilai tidak valid (di luar rentang 0-100)
    if nilai > 100 or nilai < 0:
        return "Nilai Anda tidak valid (di luar rentang 0-100)"
    # Cek Nilai A (85-100)
    elif nilai >= 85:
        return "Nilai Anda A"
    # Cek Nilai B (70-84.99...)
    elif nilai >= 70:
        return "Nilai Anda B"
    # Cek Nilai C (55-69.99...)
    elif nilai >= 55:
        return "Nilai Anda C"
    # Cek Nilai D (40-54.99...)
    elif nilai >= 40:
        return "Nilai Anda D"
    # Sisanya adalah Nilai E (0-39.99...)
    else:
        return "Nilai Anda E"

# Konfigurasi halaman Streamlit
st.title("💯 Aplikasi Konversi Nilai ke Nilai Huruf")
st.markdown("Masukkan nilai angka Anda (0-100) untuk mengetahui nilai hurufnya.")

# Input nilai dari pengguna menggunakan st.number_input
nilai = st.number_input(
    "Masukkan Nilai Anda (0-100):", 
    min_value=0.0, 
    max_value=100.0, 
    value=50.0, 
    step=0.1, 
    format="%.2f"
)

# Tombol untuk mengecek hasil
if st.button("Cek Nilai"):
    hasil = cek_nilai(nilai)
    
    # Tampilkan hasil
    if "tidak valid" in hasil:
        st.error(hasil)
    elif "A" in hasil:
        st.balloons()
        st.success(hasil)
    else:
        st.info(hasil)