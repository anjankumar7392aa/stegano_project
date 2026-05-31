from PIL import Image
import numpy as np
import base64
from Crypto.Cipher import AES
from Crypto.Hash import SHA256


# ----------------------------------------------------
#  KEY DERIVATION (SHA256 → 32 bytes)
# ----------------------------------------------------
def derive_key(passphrase: str):
    return SHA256.new(passphrase.encode()).digest()[:32]


# ----------------------------------------------------
#  AES ENCRYPT
# ----------------------------------------------------
def aes_encrypt(key: bytes, plaintext: str):
    cipher = AES.new(key, AES.MODE_GCM)
    ciphertext, tag = cipher.encrypt_and_digest(plaintext.encode())
    return base64.b64encode(cipher.nonce + tag + ciphertext).decode()


# ----------------------------------------------------
#  AES DECRYPT
# ----------------------------------------------------
def aes_decrypt(key: bytes, payload_b64: str):
    data = base64.b64decode(payload_b64)
    nonce, tag, ciphertext = data[:16], data[16:32], data[32:]
    cipher = AES.new(key, AES.MODE_GCM, nonce=nonce)
    plaintext = cipher.decrypt_and_verify(ciphertext, tag)
    return plaintext.decode()


# ----------------------------------------------------
#  BIT HELPERS
# ----------------------------------------------------
def text_to_bits(s):
    return ''.join(f"{ord(c):08b}" for c in s)


def bits_to_text(bits):
    chars = [bits[i:i+8] for i in range(0, len(bits), 8)]
    return ''.join(chr(int(c, 2)) for c in chars)


# ----------------------------------------------------
#  LSB EMBEDDING (FIXED VERSION)
# ----------------------------------------------------
def embed(img: Image.Image, payload_b64: str):

    arr = np.array(img.convert("RGB"))
    signature_bits = text_to_bits("STG")
    payload_bits = ''.join(f"{ord(ch):08b}" for ch in payload_b64)
    length_bits = f"{len(payload_bits):032b}"

    full = signature_bits + length_bits + payload_bits

    flat = arr.flatten().astype(int)   # 🔥 FORCE SIGNED SAFE INTS

    if len(full) > len(flat):
        raise Exception("Payload too large for this image")

    for i, bit in enumerate(full):
        flat[i] = ((flat[i] & ~1) | int(bit)) & 255   # ALWAYS 0–255 SAFE

    flat = flat.astype(np.uint8)                      # 🔥 Convert back

    return Image.fromarray(flat.reshape(arr.shape))


# ----------------------------------------------------
#  LSB EXTRACTION
# ----------------------------------------------------
def extract(img: Image.Image):

    arr = np.array(img.convert("RGB")).flatten()

    # READ SIGNATURE
    sig_bits = ''.join(str(arr[i] & 1) for i in range(24))
    signature = bits_to_text(sig_bits)

    if signature != "STG":
        raise Exception("❌ Not a valid stego image")

    # READ PAYLOAD LENGTH
    length_bits = ''.join(str(arr[24+i] & 1) for i in range(32))
    payload_len = int(length_bits, 2)

    # READ PAYLOAD BITS
    payload_bits = ''.join(str(arr[56+i] & 1) for i in range(payload_len))

    return bits_to_text(payload_bits)
