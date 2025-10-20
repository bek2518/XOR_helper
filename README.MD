# 🔐 XOR Helper

A modern and user-friendly CLI tool for XOR cipher analysis and manipulation. 
Helpful for CTF challenges and cryptographic exercises.

## ✨ Features
- XOR **encrypt/decrypt** using repeating keys  
- **Derive partial keys** when plaintext is partially known  
- Automatic **input detection** (hex / base64 / ASCII)
## 💡 Inspired by:
- [Code-N-Crax | adwaCTF](https://t.me/codeNcrax)  XOR CTF challenges 
---

## 🧩 Installation

```bash
git clone https://github.com/bek2518/XOR_helper.git
cd XOR_helper
pip install colorama
chmod +x xor_helper.py
```

(Optional for global usage)

```bash
sudo mv xor_helper.py /usr/local/bin/xor-helper
xor-helper --help
```

---

## 🚀 Usage

### 🔍 Derive Key Fragment
```bash
python3 xor_helper.py --cipher <CIPHER TEXT TO DECRYPT> \
                     --known-plain <KNOWN_TEXT> \
                     --mode derive
```

### 🔓 Decrypt Ciphertext
```bash
python3 xor_helper.py --cipher <CIPHER TEXT TO DECRYPT> \
                     --key <KEY> \
                     --mode decrypt
```

### 🔒 Encrypt Plaintext
```bash
python3 xor_helper.py --cipher <TEXT TO ENCRYPT \
                     --key <KEY> \
                     --mode encrypt
```

---

## ⚙️ Options

| Option | Description |
|--------|--------------|
| `--cipher` | Ciphertext or plaintext (hex/base64/ascii) |
| `--key` | Key for encryption/decryption |
| `--known-plain` | Known plaintext for deriving key fragments |
| `--mode` | One of `encrypt`, `decrypt`, `derive` |
| `--out` | Save result to a file |
| `--no-banner` | Suppress banner output |

---

## 🧠 Example Output

![decryption](image.png)


---

## 📄 License
MIT License © 2025 7h3D0c
