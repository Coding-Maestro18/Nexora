import json
from pathlib import Path
from web3 import Web3
RPC_URL = "http://127.0.0.1:8545"
w3 = Web3(Web3.HTTPProvider(RPC_URL))
DEFAULT_ACCOUNT = "0xf39Fd6e51aad88F6F4ce6aB8827279cffFb92266"
DEFAULT_PRIVATE_KEY = "0xac0974bec39a17e36ba4a6b4d238ff944bacb478cbed5efcae784d7bf4f2ff80"
def get_contract(contract_address: str):
    # Locate project root (Nexora/) regardless of execution directory
    current = Path(__file__).resolve().parent
    while current.name != "Nexora" and current != current.parent:
        current = current.parent
    abi_path = current / "contracts" / "out" / "NexoraPerpetual.sol" / "NexoraPerpetual.json"
    if not abi_path.exists():
        raise FileNotFoundError(f"ABI file not found at {abi_path}. Did you run 'forge build' inside contracts/?")
    with open(abi_path, "r") as f:
        artifact = json.load(f)
    return w3.eth.contract(address=Web3.to_checksum_address(contract_address), abi=artifact["abi"])
def execute_open_position(contract_address: str, collateral: int, leverage: int, max_leverage: int, margin_pct: int,
                          zk_hash: str):
    contract = get_contract(contract_address)
    account = Web3.to_checksum_address(DEFAULT_ACCOUNT)
    tx = contract.functions.openPosition(
        collateral,
        leverage,
        max_leverage,
        margin_pct,
        bytes.fromhex(zk_hash.replace("0x", ""))
    ).build_transaction({
        "from": account,
        "nonce": w3.eth.get_transaction_count(account),
        "gas": 300000,
        "gasPrice": w3.eth.gas_price
    })
    signed_tx = w3.eth.account.sign_transaction(tx, private_key=DEFAULT_PRIVATE_KEY)
    tx_hash = w3.eth.send_raw_transaction(signed_tx.raw_transaction)
    receipt = w3.eth.wait_for_transaction_receipt(tx_hash)
    return receipt.transactionHash.hex()