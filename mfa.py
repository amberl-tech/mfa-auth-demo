import pyotp
import qrcode
import os

SECRET_FILE = "secret.key"

# Load or generate secret
def get_secret():
    if os.path.exists(SECRET_FILE):
        with open(SECRET_FILE, "r") as f:
            return f.read().strip()
    else:
        secret = pyotp.random_base32()
        with open(SECRET_FILE, "w") as f:
            f.write(secret)
        return secret

secret = get_secret()
print("Your MFA Secret Key:", secret)

# Create TOTP object
totp = pyotp.TOTP(secret)

# Generate QR code only if it doesn't exist
if not os.path.exists("mfa_qr.png"):
    uri = totp.provisioning_uri(name="amber@example.com", issuer_name="Amber MFA Demo")
    qr = qrcode.make(uri)
    qr.save("mfa_qr.png")
    print("QR code saved as mfa_qr.png")

# Ask for code
try:
    code = input("Enter the 6-digit code from your authenticator app: ").strip()

    if not code.isdigit() or len(code) != 6:
        raise ValueError("Invalid input. Please enter a 6-digit number.")

    if totp.verify(code):
        print("✔ Code is valid! Authentication successful.")
    else:
        print("✘ Invalid or expired code. Try again.")

except Exception as e:
    print("Error:", e)
