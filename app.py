import streamlit as st
import random
import string


def generate_password(length, uppercase, lowercase, digits, symbols):
    characters = ""

    if uppercase:
        characters += string.ascii_uppercase

    if lowercase:
        characters += string.ascii_lowercase

    if digits:
        characters += string.digits

    if symbols:
        characters += string.punctuation

    if not characters:
        return None

    password = ''.join(random.choice(characters) for _ in range(length))
    return password


def password_strength(password):
    score = 0

    if len(password) >= 8:
        score += 1

    if any(char.isupper() for char in password):
        score += 1

    if any(char.islower() for char in password):
        score += 1

    if any(char.isdigit() for char in password):
        score += 1

    if any(char in string.punctuation for char in password):
        score += 1

    if score <= 2:
        return "🔴 Weak Password"

    elif score <= 4:
        return "🟡 Medium Password"

    else:
        return "🟢 Strong Password"


st.set_page_config(
    page_title="Password Generator",
    page_icon="🔐",
    layout="centered"
)

st.title("🔐 Secure Password Generator")
st.write("Generate strong and secure passwords instantly.")

length = st.slider(
    "Select Password Length",
    min_value=4,
    max_value=50,
    value=12
)

st.subheader("⚙️ Password Options")

uppercase = st.checkbox("Include Uppercase Letters (A-Z)", value=True)
lowercase = st.checkbox("Include Lowercase Letters (a-z)", value=True)
digits = st.checkbox("Include Numbers (0-9)", value=True)
symbols = st.checkbox("Include Special Characters (!@#$)", value=True)

if st.button("🚀 Generate Password"):

    password = generate_password(
        length,
        uppercase,
        lowercase,
        digits,
        symbols
    )

    if password:
        st.success("Password Generated Successfully!")

        st.code(password)

        st.subheader("📊 Password Strength")
        st.write(password_strength(password))

    else:
        st.error("Please select at least one character type.")