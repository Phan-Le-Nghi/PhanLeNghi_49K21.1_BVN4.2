# Sinh viên: Phan Lê Nghi - STT: 31
# k = STT mod 26 = 5

def encrypt_z26(plaintext, k):
    ciphertext = ""
    for ch in plaintext:
        if ch.isalpha():
            base = ord('A') if ch.isupper() else ord('a')
            c = (ord(ch) - base + k) % 26 + base
            ciphertext += chr(c)
        else:
            ciphertext += ch
    return ciphertext

if __name__ == "__main__":
    plaintext = "PhanLeNghi"
    k = 31 % 26  # k = 5
    ciphertext = encrypt_z26(plaintext, k)

    print("BVN 4.2 - Mã hóa thay thế bằng phép cộng trong Z26")
    print("Sinh viên : Phan Lê Nghi")
    print("STT       :", 31)
    print("k (mod 26):", k)
    print("Plaintext :", plaintext)
    print("Ciphertext:", ciphertext)