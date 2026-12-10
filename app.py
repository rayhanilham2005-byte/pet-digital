
import streamlit as st
from pathlib import Path

# =====================================
# 1. CLASS INDUK
# =====================================

class Hewan:

    def __init__(self, nama):
        self.__nama = nama
        self.__lapar = 50
        self.__energi = 50
        self.__bahagia = 50

    @property
    def nama(self):
        return self.__nama

    @property
    def lapar(self):
        return self.__lapar

    @property
    def energi(self):
        return self.__energi

    @property
    def bahagia(self):
        return self.__bahagia

    def makan(self):
        self.__lapar = max(0, self.__lapar - 20)
        return f"{self.nama} sedang makan. Nyam nyam!"

    def bermain(self):
        if self.__energi < 15:
            return f"{self.nama} terlalu lelah untuk bermain!"

        self.__bahagia = min(100, self.__bahagia + 20)
        self.__energi = max(0, self.__energi - 15)
        self.__lapar = min(100, self.__lapar + 10)

        return f"{self.nama} sangat senang bermain!"

    def tidur(self):
        self.__energi = min(100, self.__energi + 30)
        self.__lapar = min(100, self.__lapar + 5)
        return f"{self.nama} sedang tidur. Zzz..."

    def suara(self):
        return "Hewan mengeluarkan suara."


# =====================================
# 2. CLASS TURUNAN
# =====================================

class Kucing(Hewan):
    def suara(self):
        return "Meowww! 🐱"


class Anjing(Hewan):
    def suara(self):
        return "Guk guk! 🐶"


class Kelinci(Hewan):
    def suara(self):
        return "Cit cit! 🐰"


class Burung(Hewan):
    def suara(self):
        return "Cuit cuit! 🐦"


class Harimau(Hewan):
    def suara(self):
        return "Rawrrrr! 🐯"


# =====================================
# 3. KONFIGURASI FOLDER SUARA
# =====================================

folder_suara = Path(__file__).parent / "suara"

def cari_audio(pola):
    hasil = list(folder_suara.glob(pola))
    return hasil[0] if hasil else None


audio_hewan = {
    "Kucing": cari_audio("*Cat_sound*.mp3"),
    "Anjing": cari_audio("*Anjing_Galak*.mp3"),
    "Kelinci": cari_audio("*Rabbit_Sounds*.mp3"),
    "Burung": cari_audio("*forest-birds*.mp3"),
    "Harimau": cari_audio("*harimau_marah-www*.mp3")
}


# =====================================
# 4. KONFIGURASI STREAMLIT
# =====================================

st.set_page_config(
    page_title="Virtual Pet Simulator",
    page_icon="🐾",
    layout="centered"
)

st.title("🐾 Virtual Pet Simulator")
st.write("Selamat datang di dunia hewan peliharaan virtual!")
st.write("Rawat hewanmu agar selalu sehat dan bahagia.")

st.divider()


# =====================================
# 5. MEMILIH DAN MEMBUAT HEWAN
# =====================================

if "pet" not in st.session_state:

    st.subheader("🐾 Buat Hewan Peliharaanmu")

    jenis = st.selectbox(
        "Pilih jenis hewan:",
        ["Kucing", "Anjing", "Kelinci", "Burung", "Harimau"]
    )

    nama = st.text_input(
        "Masukkan nama hewan:",
        placeholder="Contoh: Mochi"
    )

    if st.button("Buat Hewan Peliharaan"):

        if nama.strip():

            if jenis == "Kucing":
                pet = Kucing(nama)

            elif jenis == "Anjing":
                pet = Anjing(nama)

            elif jenis == "Kelinci":
                pet = Kelinci(nama)

            elif jenis == "Burung":
                pet = Burung(nama)

            else:
                pet = Harimau(nama)

            st.session_state.pet = pet
            st.session_state.jenis = jenis

            st.session_state.pesan = (
                f"Selamat! {nama} sekarang menjadi "
                "hewan peliharaanmu!"
            )

            st.rerun()

        else:
            st.warning("Silakan masukkan nama hewan!")


# =====================================
# 6. DASHBOARD HEWAN
# =====================================

else:

    pet = st.session_state.pet
    jenis = st.session_state.jenis

    if "pesan" not in st.session_state:
        st.session_state.pesan = "Hewanmu siap bermain!"

    st.subheader(f"🐾 Halo, {pet.nama}!")

    emoji = {
        "Kucing": "🐱",
        "Anjing": "🐶",
        "Kelinci": "🐰",
        "Burung": "🐦",
        "Harimau": "🐯"
    }

    st.markdown(
        f"<div style='text-align:center; font-size:100px;'>"
        f"{emoji[jenis]}</div>",
        unsafe_allow_html=True
    )

    st.write(f"Jenis hewan: **{jenis}**")

    # =================================
    # 7. SUARA HEWAN (AUDIO MP3)
    # =================================

    st.subheader("🔊 Suara Hewan")

    st.info(f"Suara hewan: {pet.suara()}")

    file_audio = audio_hewan[jenis]

    if file_audio and file_audio.exists():

        st.audio(
            str(file_audio),
            format="audio/mp3"
        )

    else:

        st.warning(
            f"File suara untuk {jenis} belum tersedia. "
            "Silakan tambahkan file MP3 ke folder suara."
        )

    st.divider()

    # =================================
    # 8. STATUS HEWAN
    # =================================

    st.subheader("📊 Kondisi Hewan")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("🍖 Lapar", f"{pet.lapar}%")
        st.progress(pet.lapar / 100)

    with col2:
        st.metric("⚡ Energi", f"{pet.energi}%")
        st.progress(pet.energi / 100)

    with col3:
        st.metric("❤️ Bahagia", f"{pet.bahagia}%")
        st.progress(pet.bahagia / 100)

    st.divider()

    # =================================
    # 9. AKTIVITAS HEWAN
    # =================================

    st.subheader("🎮 Ayo Rawat Hewanmu!")

    col1, col2, col3 = st.columns(3)

    with col1:
        if st.button("🍖 Makan", use_container_width=True):
            st.session_state.pesan = pet.makan()

    with col2:
        if st.button("⚽ Bermain", use_container_width=True):
            st.session_state.pesan = pet.bermain()

    with col3:
        if st.button("💤 Tidur", use_container_width=True):
            st.session_state.pesan = pet.tidur()

    st.success(st.session_state.pesan)

    st.divider()

    # =================================
    # 10. STATUS KESEJAHTERAAN
    # =================================

    st.subheader("🏆 Status Kesejahteraan")

    if pet.lapar >= 80:
        st.warning("Hewanmu sangat lapar! Segera beri makan.")

    elif pet.energi <= 20:
        st.warning("Hewanmu kelelahan! Ajak tidur.")

    elif pet.bahagia >= 80:
        st.success("Hewanmu sangat bahagia! Pertahankan!")

    else:
        st.info(
            "Hewanmu dalam kondisi cukup baik. Terus rawat!"
        )

    st.divider()

    # =================================
    # 11. RESET PERMAINAN
    # =================================

    if st.button("🔄 Mulai Petualangan Baru"):

        del st.session_state.pet
        del st.session_state.jenis

        st.session_state.pesan = ""

        st.rerun()
