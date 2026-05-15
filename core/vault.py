import os
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.backends import default_backend
import json
import base64

class SovereignVault:
    """
    Sovereign-IQ Encrypted Vault Utility
    Handles client-side encryption of personal data before storage.
    """
    
    def __init__(self, master_key: str):
        self.master_key = master_key.encode()
        self.salt = b'SovereignIQ_Salt_2024' # In production, this should be unique per user
        self.key = self._derive_key()

    def _derive_key(self):
        kdf = PBKDF2HMAC(
            algorithm=hashes.SHA256(),
            length=32,
            salt=self.salt,
            iterations=100000,
            backend=default_backend()
        )
        return kdf.derive(self.master_key)

    def encrypt_data(self, data: dict) -> str:
        aesgcm = AESGCM(self.key)
        nonce = os.urandom(12)
        data_json = json.dumps(data).encode()
        ciphertext = aesgcm.encrypt(nonce, data_json, None)
        
        # Combine nonce and ciphertext for storage
        payload = base64.b64encode(nonce + ciphertext).decode('utf-8')
        return payload

    def decrypt_data(self, payload: str) -> dict:
        aesgcm = AESGCM(self.key)
        raw_data = base64.b64decode(payload)
        nonce = raw_data[:12]
        ciphertext = raw_data[12:]
        
        decrypted_data = aesgcm.decrypt(nonce, ciphertext, None)
        return json.loads(decrypted_data.decode('utf-8'))

# Example Usage
if __name__ == "__main__":
    vault = SovereignVault("user-secret-mnemonic-phrase")
    sensitive_data = {
        "health": {"heart_rate": 72, "blood_pressure": "120/80"},
        "identity": {"name": "Alice", "dob": "1990-01-01"}
    }
    
    encrypted = vault.encrypt_data(sensitive_data)
    print(f"Encrypted Payload: {encrypted[:50]}...")
    
    decrypted = vault.decrypt_data(encrypted)
    print(f"Decrypted Data: {decrypted}")
