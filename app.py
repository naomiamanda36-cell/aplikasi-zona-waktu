import streamlit as st
from datetime import datetime
import pytz

st.set_page_config(page_title="Konversi Zona Waktu", page_icon="🕒")
st.title("🕒 Konversi Zona Waktu")
st.write("Indonesia (WIB, WITA, WIT) & Dunia")

ZONES = {
    "WIB (Jakarta) - UTC+7": "Asia/Jakarta",
    "WITA (Makassar) - UTC+8": "Asia/Makassar",
    "WIT (Jayapura) - UTC+9": "Asia/Jayapura",
    "London (GMT)": "Europe/London",
    "Dubai (GST)": "Asia/Dubai",
    "India (IST)": "Asia/Kolkata",
    "Singapura (SGT)": "Asia/Singapore",
    "Tokyo (JST)": "Asia/Tokyo",
    "Sydney (AEST)": "Australia/Sydney",
    "New York (EST)": "America/New_York",
    "Los Angeles (PST)": "America/Los_Angeles",
}

st.divider()
st.subheader("🔄 Konversi Waktu")
col1, col2 = st.columns(2)
with col1:
    dari = st.selectbox("Dari Zona:", list(ZONES.keys()), index=0)
with col2:
    ke = st.selectbox("Ke Zona:", list(ZONES.keys()), index=1)

tanggal = st.date_input("Pilih Tanggal:")
jam = st.time_input("Pilih Jam:")

if st.button("Konversi Sekarang", use_container_width=True):
    tz_dari = pytz.timezone(ZONES[dari])
    tz_ke = pytz.timezone(ZONES[ke])
    dt_awal = datetime.combine(tanggal, jam)
    dt_awal = tz_dari.localize(dt_awal)
    dt_hasil = dt_awal.astimezone(tz_ke)
    selisih = (dt_hasil.utcoffset() - dt_awal.utcoffset()).total_seconds() / 3600
    st.success(f"Hasil: {dt_hasil.strftime('%A, %d %B %Y - %H:%M')}")
    st.info(f"Dari {dari} ke {ke} selisih {int(selisih)} jam")

st.divider()
st.subheader("Jam Dunia Saat Ini")
cols = st.columns(4)
for i, (nama, tz_name) in enumerate(list(ZONES.items())[:8]):
    tz = pytz.timezone(tz_name)
    sekarang = datetime.now(tz)
    with cols[i % 4]:
        st.metric(nama.split('(')[0], sekarang.strftime("%H:%M:%S"))
        st.caption(sekarang.strftime("%d %b %Y"))

st.caption("Dibuat oleh LAAROY BAFFI MUTTAQQIIN- Tugas PTI 12")
