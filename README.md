# Stream Cipher Security Lab 2.0

> An interactive cryptography lab that shows how stream ciphers work — and how they break when used incorrectly.

![Python](https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=flat&logo=streamlit&logoColor=white)

## 🌐 Live Demo

**https://stream-cipher-security-lab-20.streamlit.app/**

## ✨ What It Covers

- Core stream-cipher equations and XOR encryption/decryption
- A toy XOR keystream construction (deliberately insecure, for teaching only)
- Keystream-reuse risks and security analysis demonstrations
- A comparison with **ChaCha20-Poly1305**, a modern authenticated cipher (via the `cryptography` library)
- Project objectives and the security concepts behind each demo

> ⚠️ **Security note:** The toy cipher in this lab is predictable by design. Never use it to protect real data — use established, authenticated cryptographic libraries instead.

## 🛠️ Tech Stack

Python · Streamlit · `cryptography` · `hashlib`

## 📁 Project Structure

| File | Purpose |
|---|---|
| `app.py` | Streamlit lab: demos, analysis, and explanations |
| `requirements.txt` | Python dependencies |

## ▶️ How to Run

```bash
git clone https://github.com/nfatima4112-ctrl/Stream-Cipher-Security-Lab-2.0.git
cd Stream-Cipher-Security-Lab-2.0
pip install -r requirements.txt
streamlit run app.py
```

---

## 👩‍💻 Author

**Noor Fatima** — BS Mathematics student, Centre for Advanced Studies in Pure and Applied Mathematics (CASPAM), Bahauddin Zakariya University. Aspiring AI/ML Engineer and Data Analyst.

[Portfolio](https://nfatima4112-ctrl.github.io/portfolio/) · [LinkedIn](https://www.linkedin.com/in/noor-fatima-080635430/) · [GitHub](https://github.com/nfatima4112-ctrl)
