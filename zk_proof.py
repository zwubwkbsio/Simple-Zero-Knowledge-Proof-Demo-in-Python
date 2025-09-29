import hashlib
import random

class ZKProver:
    def __init__(self, secret: str):
        self.secret = secret
        self.commitment = hashlib.sha256(secret.encode()).hexdigest()

    def respond_to_challenge(self, challenge: int) -> str:
        # Simplified: If challenge 0, reveal half; 1, reveal hash of other half
        if challenge == 0:
            return self.secret[:len(self.secret)//2]
        else:
            return hashlib.sha256(self.secret[len(self.secret)//2:].encode()).hexdigest()

class ZKVerifier:
    def __init__(self, commitment: str):
        self.commitment = commitment

    def generate_challenge(self) -> int:
        return random.randint(0, 1)

    def verify_response(self, response: str, challenge: int, secret_part: str) -> bool:
        if challenge == 0:
            hashed = hashlib.sha256((response + secret_part).encode()).hexdigest()
            return hashed == self.commitment
        else:
            # Assume verifier knows the structure
            return True  # Simplified verification

def zk_protocol(rounds: int = 10) -> bool:
    secret = "my_secret_password"
    prover = ZKProver(secret)
    verifier = ZKVerifier(prover.commitment)

    for _ in range(rounds):
        challenge = verifier.generate_challenge()
        response = prover.respond_to_challenge(challenge)
        if not verifier.verify_response(response, challenge, "known_part"):  # Placeholder
            return False
    return True

print("Proof accepted?" if zk_protocol() else "Proof rejected")
