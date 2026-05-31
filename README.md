# 🔐 Steganography Based Dataset Watermarking Tool

This project provides a robust solution for watermarking image datasets using a combination of **AES Encryption** and **Image Steganography**. It ensures that sensitive watermarks or metadata can be securely hidden within images without noticeably altering their visual quality, providing an extra layer of security and copyright protection.

## ✨ Features
- **AES-256 Encryption**: Encrypts the watermark text using a user-defined passphrase before hiding it.
- **LSB Steganography**: Embeds the encrypted watermark seamlessly into the Least Significant Bits of the image.
- **Web-based UI**: Intuitive interface built with **Streamlit** for easy embedding and extraction.
- **Automated Dataset Management**: Automatically saves the original and watermarked images into organized directories (`dataset_original/` and `dataset_watermarked/`).
- **Downloadable Outputs**: Instantly download the stego-image after embedding.

## 📁 Directory Structure
Upon running the app, the following directories will be automatically created (if they don't already exist):
- `dataset_original/`: Stores the original uploaded images.
- `dataset_watermarked/`: Stores the resulting stego-images containing the hidden watermark.
- `attacked/`: For testing robustness against image manipulation (noise, resizing, etc.).
- `logs/`: Stores evaluation logs and metrics.

## 🚀 How to Run

### 1. Install Dependencies
Ensure you have Python installed, then install the required packages:
```bash
pip install streamlit Pillow cryptography numpy opencv-python
```
*(Check `main_code.py` imports to ensure all dependencies are met depending on your environment).*

### 2. Start the App
Run the Streamlit application using the following command:
```bash
streamlit run app.py
```

### 3. Usage
- **Embed Mode**: Upload an image, enter a secret text/watermark, provide a secure passphrase, and click "Embed". The app will hide the text and allow you to download the watermarked image.
- **Extract Mode**: Upload a watermarked (stego) image, provide the *exact same passphrase* used during embedding, and click "Extract" to reveal the hidden watermark.

## 🛡️ Security Note
The extraction process will fail or return garbage data if the incorrect passphrase is provided, ensuring that your watermarks remain secure and confidential.
