# 🔐 MFA TOTP Authentication Demo

This project demonstrates how Multi-Factor Authentication (MFA) works using
Time-Based One-Time Passwords (TOTP), similar to Google Authenticator,
Microsoft Authenticator, and other 2FA apps.

It generates a secret key, creates a QR code for pairing with an authenticator
app, and verifies 6‑digit rotating codes.

---

## 🚀 Features

- Generates a secure TOTP secret
- Saves and loads the secret from a file (static secret)
- Creates a QR code for easy authenticator setup
- Verifies 6‑digit MFA codes
- Handles invalid input and expired codes
- Works with any TOTP authenticator app

---

## 🧠 How MFA (TOTP) Works

TOTP authentication uses:

- A **shared secret key**
- The **current timestamp**
- A hashing algorithm (HMAC‑SHA1)

Your authenticator app and this script both compute a 6‑digit code based on the
same secret + time window. If the values match, authentication succeeds.

Codes refresh every **30 seconds**.

---

## 📦 Installation

Install dependencies:

