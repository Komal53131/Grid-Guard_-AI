import hashlib
print("🔐 GridGuard AI - Cyber Security Module")
print("--------------------------------------")
# Password for system access
password = input("Enter Security Password: ")
# Hash password using SHA-256
hashed_password = hashlib.sha256(password.encode()).hexdigest()
# Stored secure hash
secure_hash = hashlib.sha256("GridGuard@123".encode()).hexdigest()
if hashed_password == secure_hash:
    print("✅ Access Granted")
    print("🔒 System Security Check: PASSED")
else:
    print("❌ Access Denied")
    print("⚠️ Unauthorized Access Detected!")