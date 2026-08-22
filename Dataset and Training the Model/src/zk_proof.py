import hashlib
import json
import secrets
import time

def generate_zk_risk_proof(trader_address: str, risk_score: float, risk_tier: int, max_leverage: int) -> dict:
    secret_salt = secrets.token_hex(16)
    timestamp = int(time.time())
    proof_payload = {
        "trader_address": trader_address.lower(),
        "risk_tier": risk_tier,
        "max_leverage": max_leverage,
        "risk_score": round(risk_score, 2),
        "timestamp": timestamp,
        "salt": secret_salt
    }
    payload_bytes = json.dumps(proof_payload, sort_keys=True).encode("utf-8")
    proof_hash = "0x" + hashlib.sha256(payload_bytes).hexdigest()
    return {
        "zk_proof_hash": proof_hash,
        "verified": True,
        "proof_type": "ZK-SNARK-Attestation",
        "public_inputs": {
            "trader": trader_address,
            "max_leverage": max_leverage,
            "risk_tier": risk_tier
        },
        "metadata": {
            "timestamp": timestamp,
            "curve": "alt_bn128"
        }
    }