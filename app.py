import streamlit as st
from PIL import Image
import os, time
from main_code import derive_key, aes_encrypt, aes_decrypt, embed, extract

# ------------------------------------------------
# APP TITLE
# ------------------------------------------------
st.title("🔐 Steganography Based Dataset Watermarking Tool")

# ------------------------------------------------
# MODE SELECT
# ------------------------------------------------
mode = st.radio("Select Mode:", ["Embed", "Extract"])

# ------------------------------------------------
# PASSKEY
# ------------------------------------------------
passphrase = st.text_input("Enter Passphrase:", type="password")

# ------------------------------------------------
# AUTO FOLDER CREATION
# ------------------------------------------------
os.makedirs("dataset_original", exist_ok=True)
os.makedirs("dataset_watermarked", exist_ok=True)
os.makedirs("logs", exist_ok=True)
os.makedirs("attacked", exist_ok=True)


# ===========================================================
#  EMBED MODE
# ===========================================================
if mode == "Embed":

    img = st.file_uploader("Upload Image", type=["png", "jpg", "jpeg"])
    msg = st.text_input("Watermark Text")

    if st.button("Embed"):

        key = derive_key(passphrase)
        enc_msg = aes_encrypt(key, msg)

        image = Image.open(img)
        stego = embed(image, enc_msg)

        timestamp = int(time.time())

        orig_name = f"orig_{timestamp}.png"
        image.save(f"dataset_original/{orig_name}")

        stego_name = f"stego_{timestamp}.png"
        stego.save(f"dataset_watermarked/{stego_name}")
        stego.save("output.png")   # IMPORTANT

        st.success("🎉 SUCCESS! Watermark Embedded")

        # 🔽 🔽 HERE IS THE DOWNLOAD BUTTON 🔽 🔽
        st.download_button(
            label="⬇ Download Output Image",
            data=open("output.png","rb"),
            file_name=stego_name,
            mime="image/png"
        )

        st.image(stego, caption="Stego Image", use_column_width=True)



# ===========================================================
#  EXTRACT MODE
# ===========================================================
else:

    img = st.file_uploader("Upload Stego Image", type=["png", "jpg", "jpeg"])

    if st.button("Extract"):

        if img is None:
            st.error("⚠ Upload stego image first")
            st.stop()

        key = derive_key(passphrase)

        try:
            hidden_data = extract(Image.open(img))
            decrypted = aes_decrypt(key, hidden_data)

            st.success("🔓 Recovered Watermark:")
            st.write(decrypted)

        except Exception as e:
            st.error("❌ Extraction failed — Possibly wrong image or wrong key")
            st.error(str(e))
