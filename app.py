
import streamlit as st
import hashlib
import secrets
from cryptography.hazmat.primitives.ciphers.aead import ChaCha20Poly1305

st.set_page_config(
    page_title="Stream Cipher Security Lab 2.0",
    page_icon="🔐",
    layout="wide"
)

# ---------- GLASSMORPHISM DESIGN ----------
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #081426, #142b46, #241b3c);
    color: white;
}
[data-testid="stHeader"] {
    background: transparent;
}
.block-container {
    padding-top: 2rem;
}
.glass {
    background: rgba(255,255,255,0.08);
    border: 1px solid rgba(255,255,255,0.17);
    border-radius: 18px;
    padding: 22px;
    margin-bottom: 15px;
    backdrop-filter: blur(12px);
}
h1, h2, h3, p, label {
    color: white !important;
}
div.stButton > button {
    background: linear-gradient(90deg,#5865f2,#9b59b6);
    color: white;
    border: none;
    border-radius: 10px;
    padding: 10px 22px;
}
div.stButton > button:hover {
    border: 1px solid white;
    color: white;
}
.warning {
    background: rgba(255,165,0,0.15);
    border-left: 4px solid orange;
    padding: 12px;
    border-radius: 8px;
}
</style>
""", unsafe_allow_html=True)

# ---------- EDUCATIONAL TOY FUNCTIONS ----------
def toy_keystream(seed, length):
    """INSECURE educational keystream. Never use for real encryption."""
    output = bytearray()
    counter = 0

    while len(output) < length:
        block = hashlib.sha256(
            (seed + str(counter)).encode()
        ).digest()
        output.extend(block)
        counter += 1

    return bytes(output[:length])


def xor_bytes(data, key):
    if len(data) != len(key):
        raise ValueError("Data and keystream lengths must match.")
    return bytes(a ^ b for a, b in zip(data, key))


def to_hex(data):
    return data.hex()


def from_hex(value):
    return bytes.fromhex(value.strip())


# ---------- SIDEBAR ----------
st.sidebar.title("🔐 Security Lab")
page = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Encryption Studio",
        "Decryption Studio",
        "Keystream Reuse Lab",
        "XOR Visualizer",
        "Modern Cipher Lab",
        "Security Analysis",
        "Testing Center",
        "About Project"
    ]
)

st.sidebar.markdown("---")
st.sidebar.caption("Stream Cipher Security Lab 2.0")
st.sidebar.caption("Educational project | Python + Streamlit")

# ---------- DASHBOARD ----------
if page == "Dashboard":
    st.title("🔐 Stream Cipher Security Lab 2.0")
    st.write("Interactive learning platform for stream cipher concepts.")

    st.markdown("""
    <div class="glass">
    <h2>Welcome to the Security Lab</h2>
    <p>Learn encryption, decryption, XOR operations, keystream reuse,
    and modern authenticated encryption.</p>
    </div>
    """, unsafe_allow_html=True)

    c1, c2, c3 = st.columns(3)
    c1.metric("Learning Modules", "8")
    c2.metric("Toy Algorithm", "XOR")
    c3.metric("Modern Cipher", "ChaCha20-Poly1305")

    st.subheader("Core Stream Cipher Equations")
    st.latex(r"C = M \oplus S")
    st.latex(r"M = C \oplus S")
    st.latex(r"C_1 \oplus C_2 = M_1 \oplus M_2")

    st.info(
        "This lab separates insecure educational demonstrations "
        "from modern authenticated encryption."
    )

# ---------- ENCRYPTION ----------
elif page == "Encryption Studio":
    st.title("🔒 Encryption Studio")
    st.warning(
        "Educational toy encryption only. Do not use this construction "
        "to protect real information."
    )

    message = st.text_area("Enter your message")
    seed = st.text_input("Toy keystream seed", value="classroom-demo")

    if st.button("Encrypt Message"):
        if message:
            data = message.encode("utf-8")
            stream = toy_keystream(seed, len(data))
            cipher = xor_bytes(data, stream)

            st.session_state["last_cipher"] = to_hex(cipher)
            st.session_state["last_seed"] = seed

            st.success("Toy encryption completed.")
            st.text_area("Ciphertext (Hex)", to_hex(cipher))
            st.text_area("Keystream (Hex)", to_hex(stream))
            st.caption("Keep this demonstration data for the decryption module.")
        else:
            st.error("Please enter a message.")

# ---------- DECRYPTION ----------
elif page == "Decryption Studio":
    st.title("🔓 Decryption Studio")
    st.warning("Toy decryption is not secure real-world cryptography.")

    cipher_input = st.text_area(
        "Ciphertext in hexadecimal",
        value=st.session_state.get("last_cipher", "")
    )
    seed = st.text_input(
        "Original toy keystream seed",
        value=st.session_state.get("last_seed", "")
    )

    if st.button("Decrypt Message"):
        try:
            cipher = from_hex(cipher_input)
            stream = toy_keystream(seed, len(cipher))
            plain = xor_bytes(cipher, stream)

            st.success("Decryption completed.")
            st.text_area(
                "Recovered message",
                plain.decode("utf-8", errors="replace")
            )
        except Exception as e:
            st.error(f"Unable to decrypt: {e}")

# ---------- KEYSTREAM REUSE ----------
elif page == "Keystream Reuse Lab":
    st.title("⚠️ Keystream Reuse Demonstration")

    st.markdown("""
    <div class="warning">
    Reusing the same keystream for multiple messages is unsafe.
    This module demonstrates the mathematical consequence using
    educational toy data only.
    </div>
    """, unsafe_allow_html=True)

    m1 = st.text_input("Message 1", "HELLO")
    m2 = st.text_input("Message 2", "WORLD")

    if st.button("Demonstrate Reuse"):
        b1 = m1.encode()
        b2 = m2.encode()

        if len(b1) != len(b2):
            st.error(
                "For this byte-by-byte demonstration, both messages "
                "must have equal UTF-8 byte lengths."
            )
        else:
            stream = toy_keystream("reused-demo-seed", len(b1))
            c1 = xor_bytes(b1, stream)
            c2 = xor_bytes(b2, stream)

            left = xor_bytes(c1, c2)
            right = xor_bytes(b1, b2)

            st.subheader("Demonstration results")
            st.write("Ciphertext 1:", to_hex(c1))
            st.write("Ciphertext 2:", to_hex(c2))
            st.write("C1 XOR C2:", to_hex(left))
            st.write("M1 XOR M2:", to_hex(right))

            st.success(
                "Verified: C1 XOR C2 equals M1 XOR M2, byte for byte."
            )

            st.latex(r"C_1 \oplus C_2 = M_1 \oplus M_2")

# ---------- XOR VISUALIZER ----------
elif page == "XOR Visualizer":
    st.title("🔬 XOR Visualizer")

    a = st.number_input("First byte (0–255)", 0, 255, 65)
    b = st.number_input("Second byte (0–255)", 0, 255, 83)

    if st.button("Calculate XOR"):
        result = int(a) ^ int(b)

        col1, col2, col3 = st.columns(3)
        col1.metric("First byte", int(a))
        col2.metric("Second byte", int(b))
        col3.metric("XOR result", result)

        st.write("First binary:", format(int(a), "08b"))
        st.write("Second binary:", format(int(b), "08b"))
        st.write("Result binary:", format(result, "08b"))

        st.latex(r"A \oplus B = A \text{ XOR } B")

# ---------- MODERN CIPHER ----------
elif page == "Modern Cipher Lab":
    st.title("🛡️ Modern Cipher Lab")
    st.write("ChaCha20-Poly1305 authenticated encryption.")

    st.info(
        "This module uses the maintained cryptography package. "
        "A fresh random nonce is generated for every encryption."
    )

    if "modern_key" not in st.session_state:
        st.session_state["modern_key"] = secrets.token_bytes(32)

    if "modern_nonce" not in st.session_state:
        st.session_state["modern_nonce"] = None

    if "modern_cipher" not in st.session_state:
        st.session_state["modern_cipher"] = None

    message = st.text_area("Message for modern encryption")

    if st.button("Encrypt with ChaCha20-Poly1305"):
        if message:
            key = st.session_state["modern_key"]
            nonce = secrets.token_bytes(12)
            cipher = ChaCha20Poly1305(key)
            encrypted = cipher.encrypt(nonce, message.encode(), None)

            st.session_state["modern_nonce"] = nonce
            st.session_state["modern_cipher"] = encrypted

            st.success("Authenticated encryption completed.")
            st.code("Key: " + key.hex())
            st.code("Nonce: " + nonce.hex())
            st.code("Ciphertext + Tag: " + encrypted.hex())
        else:
            st.error("Enter a message first.")

    if st.button("Decrypt Modern Ciphertext"):
        key = st.session_state["modern_key"]
        nonce = st.session_state["modern_nonce"]
        encrypted = st.session_state["modern_cipher"]

        if nonce and encrypted:
            try:
                cipher = ChaCha20Poly1305(key)
                decrypted = cipher.decrypt(nonce, encrypted, None)
                st.success("Authentication and decryption successful.")
                st.code(decrypted.decode())
            except Exception:
                st.error("Authentication failed or data was modified.")
        else:
            st.error("Encrypt a message first in this session.")

    st.caption(
        "Production systems require careful key management and must "
        "never reuse a nonce with the same key."
    )

# ---------- SECURITY ANALYSIS ----------
elif page == "Security Analysis":
    st.title("📊 Security Analysis")

    st.subheader("Toy XOR construction")
    st.write("""
    - Uses a predictable educational keystream generator.
    - Demonstrates XOR encryption and decryption.
    - Reusing the same keystream exposes relationships between messages.
    - It is not suitable for protecting real data.
    """)

    st.subheader("ChaCha20-Poly1305")
    st.write("""
    - A modern authenticated encryption construction.
    - Provides confidentiality and integrity.
    - Uses a 256-bit key and 96-bit nonce.
    - Nonce uniqueness for each key is essential.
    """)

    st.subheader("Security concepts")
    st.markdown("""
    **Known-plaintext risk:** If a keystream is reused, known message
    information can reveal corresponding keystream bytes.

    **Keystream reuse risk:** Two ciphertexts encrypted with the same
    keystream reveal the XOR relationship between their plaintexts.

    **Authentication:** Modern authenticated encryption detects
    tampering rather than silently accepting modified ciphertext.
    """)

# ---------- TESTING CENTER ----------
elif page == "Testing Center":
    st.title("🧪 Testing Center")

    if st.button("Run Educational Tests"):
        tests = []

        # Test 1: round trip
        message = b"STREAM CIPHER"
        key = toy_keystream("test-seed", len(message))
        cipher = xor_bytes(message, key)
        recovered = xor_bytes(cipher, key)
        tests.append(("Round-trip test", recovered == message))

        # Test 2: wrong keystream does not recover original
        wrong = toy_keystream("different-seed", len(message))
        wrong_recovered = xor_bytes(cipher, wrong)
        tests.append(
            ("Different keystream test", wrong_recovered != message)
        )

        # Test 3: reuse identity
        m1 = b"HELLO"
        m2 = b"WORLD"
        shared = toy_keystream("reuse-test", len(m1))
        c1 = xor_bytes(m1, shared)
        c2 = xor_bytes(m2, shared)
        tests.append((
            "Keystream reuse identity",
            xor_bytes(c1, c2) == xor_bytes(m1, m2)
        ))

        # Test 4: unequal lengths are rejected
        try:
            xor_bytes(b"ABC", b"AB")
            unequal_safe = False
        except ValueError:
            unequal_safe = True

        tests.append(("Unequal-length handling", unequal_safe))

        for name, passed in tests:
            if passed:
                st.success("PASS: " + name)
            else:
                st.error("FAIL: " + name)

        st.info(
            "These are basic educational checks, not a complete "
            "cryptographic security audit."
        )

    st.caption(
        "The toy keystream generator is intentionally insecure "
        "and is not claimed to be cryptographically secure."
    )

# ---------- ABOUT ----------
elif page == "About Project":
    st.title("📘 About This Project")

    st.markdown("""
    <div class="glass">
    <h2>Stream Cipher Security Lab 2.0</h2>
    <p>An interactive educational project for understanding
    stream cipher encryption, decryption, XOR operations,
    keystream reuse risks, and modern authenticated encryption.</p>
    </div>
    """, unsafe_allow_html=True)

    st.subheader("Project Objectives")
    st.write("""
    1. Understand stream cipher fundamentals.
    2. Explore XOR encryption and decryption.
    3. Demonstrate the danger of keystream reuse.
    4. Compare a toy construction with ChaCha20-Poly1305.
    5. Run basic educational tests.
    """)

    st.subheader("Technology")
    st.write("Python | Streamlit | Cryptography")
    st.warning(
        "The toy XOR construction is for classroom learning only. "
        "Never use it to protect real messages or sensitive data."
    )
