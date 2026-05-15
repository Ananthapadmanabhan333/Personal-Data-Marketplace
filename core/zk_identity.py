import hashlib

class ZKProofIdentity:
    """
    Sovereign-IQ Zero-Knowledge Proof Simulation
    Demonstrates "Proof of Membership" or "Proof of Attribute" without disclosure.
    Using a simplified Hash-based Commitment/Challenge.
    """

    @staticmethod
    def generate_commitment(secret: str, salt: str):
        """
        User creates a commitment to their secret (e.g., Birth Year).
        """
        combined = f"{secret}:{salt}".encode()
        return hashlib.sha256(combined).hexdigest()

    @staticmethod
    def prove_age_over_18(birth_year: int, current_year: int = 2024):
        """
        Simulates a ZK-Proof that a user is over 18.
        In a real system, this would use a Groth16 proof from Circom.
        """
        is_over_18 = (current_year - birth_year) >= 18
        
        # We generate a "Proof" string which is actually a signed statement 
        # that the verification passed the circuit logic.
        if is_over_18:
            return {
                "proof_valid": True,
                "statement": "Age >= 18",
                "circuit_hash": "0xabc123...zkp",
                "public_inputs": [current_year]
            }
        return {"proof_valid": False}

# Demonstration
if __name__ == "__main__":
    print("--- Sovereign-IQ ZK-Proof Simulation ---")
    
    # User Case: Alice (born 1995) needs to prove she is over 18 to a liquor store.
    user_birth_year = 1995
    
    print(f"Alice's Secret Data: Birth Year {user_birth_year}")
    
    # Alice generates a proof locally
    proof = ZKProofIdentity.prove_age_over_18(user_birth_year)
    
    print("\nAlice sends the following Proof to the Verifier:")
    print(f"JSON Payload: {proof}")
    
    # Verifier (The App) checks the proof
    if proof["proof_valid"]:
        print("\n[VERIFIER]: Proof ACCEPTED. Alice is 18+. Actual Birth Year was NEVER shared.")
    else:
        print("\n[VERIFIER]: Proof REJECTED.")
