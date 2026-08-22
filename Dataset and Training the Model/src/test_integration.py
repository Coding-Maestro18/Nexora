import sys
from pathlib import Path
from web3 import Web3
ROOT_DIR = Path(__file__).resolve().parent
if ROOT_DIR.name == "src":
    SRC_DIR = ROOT_DIR
    CONTRACTS_DIR = ROOT_DIR.parent.parent / "contracts"
else:
    SRC_DIR = ROOT_DIR / "Dataset and Training the Model" / "src"
    CONTRACTS_DIR = ROOT_DIR / "contracts"
sys.path.append(str(SRC_DIR.parent))
from src.risk_model import predict_risk
from src.zk_proof import generate_zk_risk_proof
from src.blockchain_client import execute_open_position, get_contract, DEFAULT_ACCOUNT, DEFAULT_PRIVATE_KEY, w3
sample_trader = {
    "total_trades": 120,
    "win_rate": 0.58,
    "avg_leverage": 2.5,
    "max_leverage": 3.0,
    "avg_drawdown": 0.12,
    "liquidation_rate": 0.02
}
assessment = predict_risk(sample_trader, market_condition="Low", balance=10000.0)
print(
    f"[ML Model] Tier: {assessment['risk_tier']} ({assessment['risk_label']}) | Risk Score: {assessment['risk_score']}")
print(
    f"[Risk Limits] Suggested Leverage: {assessment['suggested_leverage']}x | Max Position Size: ₹{assessment['max_position_size']}")
trader_address = DEFAULT_ACCOUNT
zk_proof = generate_zk_risk_proof(
    trader_address=trader_address,
    risk_score=assessment["risk_score"],
    risk_tier=assessment["risk_tier"],
    max_leverage=assessment["suggested_leverage"]
)
print(f"[ZK Module] Generated Hash: {zk_proof['zk_proof_hash']}")
CONTRACT_ADDRESS = "0x5FbDB2315678afecb367f032d93F642f64180aa3"
def ensure_deposit(contract_address: str, amount: int = 10000):
    contract = get_contract(contract_address)
    account = Web3.to_checksum_address(DEFAULT_ACCOUNT)
    current_balance = contract.functions.getBalance(account).call()

    if current_balance < amount:
        print(f"[Blockchain] Depositing ₹{amount} simulated INR...")
        tx = contract.functions.depositSimulation(amount).build_transaction({
            "from": account,
            "nonce": w3.eth.get_transaction_count(account),
            "gas": 100000,
            "gasPrice": w3.eth.gas_price
        })
        signed_tx = w3.eth.account.sign_transaction(tx, private_key=DEFAULT_PRIVATE_KEY)
        tx_hash = w3.eth.send_raw_transaction(signed_tx.raw_transaction)
        w3.eth.wait_for_transaction_receipt(tx_hash)
        print(f"[Blockchain] Initial deposit confirmed.")
try:
    ensure_deposit(CONTRACT_ADDRESS, 10000)
    tx_hash = execute_open_position(
        contract_address=CONTRACT_ADDRESS,
        collateral=int(assessment["suggested_collateral"]),
        leverage=int(assessment["suggested_leverage"]),
        max_leverage=int(assessment["suggested_leverage"]),
        margin_pct=20,
        zk_hash=zk_proof["zk_proof_hash"]
    )
    print(f"[Blockchain] Position successfully opened on Anvil! Tx Hash: {tx_hash}")
except Exception as e:
    print(f"[Blockchain Error] {e}")