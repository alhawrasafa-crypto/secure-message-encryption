import streamlit as st
import os
import base64
from cryptography.hazmat.primitives.ciphers.aead import ChaCha20Poly1305

st.set_page_config(
    page_title="Secure Message Encryption",
    page_icon="🔐",
    layout="centered"
)

st.markdown("""
<style>
.stApp {
    background-color: #142B4A;
    color: white;
}
h1, h2, h3, p, label {
    color: white !important;
}
.stButton button {
    background-color: #D4AF62;
    color: #142B4A;
    font-weight: bold;
    border-radius: 10px;
}
</style>
""", unsafe_allow_html=True)

st.image("logo.png", width=150)
st.title("🔐 Secure Message Encryption System")

st.markdown("""
### Al-Mustansiriyah University
**College of Engineering**  
**Computer Engineering Department**
""")

st.divider()

st.subheader("ChaCha20-Poly1305 Encryption")

message = st.text_area("Enter Your Message")

if "key" not in st.session_state:
    st.session_state.key = ChaCha20Poly1305.generate_key()

if st.button("Generate New Key"):
    st.session_state.key = ChaCha20Poly1305.generate_key()
    st.success("New key generated successfully!")

if st.button("Encrypt"):
    if message:
        nonce = os.urandom(12)
        cipher = ChaCha20Poly1305(st.session_state.key)
        encrypted = cipher.encrypt(
            nonce, message.encode(), b"ChaCha20-Poly1305-Project"
        )
        result = nonce + encrypted
        st.session_state.encrypted = base64.b64encode(result).decode()
        st.success("Message encrypted successfully!")

if "encrypted" in st.session_state:
    st.text_area(
        "Encrypted Message",
        st.session_state.encrypted,
        height=120
    )

    if st.button("Decrypt"):
        try:
            data = base64.b64decode(st.session_state.encrypted)
            nonce = data[:12]
            ciphertext = data[12:]

            cipher = ChaCha20Poly1305(st.session_state.key)
            decrypted = cipher.decrypt(
                nonce, ciphertext, b"ChaCha20-Poly1305-Project"
            )

            st.success("Decrypted Message:")
            st.write(decrypted.decode())

        except Exception:
            st.error("Decryption failed!")

st.divider()

st.markdown("""
**PROJECT PREPARED BY**

AL-Hawraa Safaa Ibrahim  
Ayat Ali Kadim
""")