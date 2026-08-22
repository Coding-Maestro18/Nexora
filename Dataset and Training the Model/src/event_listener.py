import time
from web3 import Web3
from src.blockchain_client import get_contract, RPC_URL
w3 = Web3(Web3.HTTPProvider(RPC_URL))
def listen_to_contract_events(contract_address: str, poll_interval: float = 2.0):
    contract = get_contract(contract_address)
    latest_block = w3.eth.block_number
    print(f"[*] Subscribed to NexoraPerpetual events at {contract_address} (Starting block: {latest_block})")
    while True:
        try:
            current_block = w3.eth.block_number
            if current_block > latest_block:
                open_events = contract.events.PositionOpened.get_logs(from_block=latest_block + 1, to_block=current_block)
                for event in open_events:
                    args = event["args"]
                    print(f"[EVENT: PositionOpened] Trader: {args['user']} | Size: ₹{args['positionSize']} | Leverage: {args['leverage']}x | ZK Hash: {args['zkProofHash'].hex()}")
                price_events = contract.events.PriceUpdated.get_logs(from_block=latest_block + 1, to_block=current_block)
                for event in price_events:
                    print(f"[EVENT: PriceUpdated] New ETH Price: ₹{event['args']['newPrice']}")
                liq_events = contract.events.PositionLiquidated.get_logs(from_block=latest_block + 1, to_block=current_block)
                for event in liq_events:
                    args = event["args"]
                    print(f"[EVENT: LIQUIDATION] Trader: {args['user']} | Collateral Lost: ₹{args['collateralLost']} @ Price ₹{args['liquidationPrice']}")
                latest_block = current_block
            time.sleep(poll_interval)
        except Exception as e:
            print(f"[Listener Error] {e}")
            time.sleep(poll_interval)

if __name__ == "__main__":
    CONTRACT_ADDRESS = "0x5FbDB2315678afecb367f032d93F642f64180aa3"
    listen_to_contract_events(CONTRACT_ADDRESS)