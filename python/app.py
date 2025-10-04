from web3 import Web3
import json
import os

# Connect to local Ganache
w3 = Web3(Web3.HTTPProvider("http://127.0.0.1:8545"))
assert w3.is_connected(), "⚠️ Cannot connect to blockchain"

# Load compiled contract
with open("../build/IdentityRegistry.json") as f:
    contract_data = json.load(f)

abi = contract_data["abi"]
bytecode = contract_data["evm"]["bytecode"]["object"]

# Deploy contract (only once)
account = w3.eth.accounts[0]
contract = w3.eth.contract(abi=abi, bytecode=bytecode)
tx_hash = contract.constructor().transact({"from": account})
tx_receipt = w3.eth.wait_for_transaction_receipt(tx_hash)
contract_instance = w3.eth.contract(address=tx_receipt.contractAddress, abi=abi)

print(f"✅ Contract deployed at {tx_receipt.contractAddress}\n")

def register(username, pubkey):
    try:
        tx = contract_instance.functions.registerUser(username, pubkey).transact({"from": account})
        w3.eth.wait_for_transaction_receipt(tx)
        print(f"👤 Registered {username} with public key {pubkey}")
    except Exception as e:
        print(f"❌ Registration failed: {e}")

def get_key(username):
    try:
        key, addr = contract_instance.functions.getPublicKey(username).call()
        print(f"🔑 {username} → {key} (owner: {addr})")
    except:
        print("❌ User not found")

def menu():
    while True:
        print("\n=== DPKI Registry ===")
        print("1. Register new user")
        print("2. Get public key")
        print("3. Exit")
        choice = input("Select: ")
        if choice == "1":
            u = input("Username: ")
            k = input("Public Key: ")
            register(u, k)
        elif choice == "2":
            u = input("Username: ")
            get_key(u)
        elif choice == "3":
            break
        else:
            print("Invalid choice.")

menu()
