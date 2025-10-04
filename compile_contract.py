import json, os
from solcx import compile_standard, install_solc

# Install the Solidity compiler version matching your contract
install_solc("0.8.0")

# Read the contract
with open("contracts/IdentityRegistry.sol", "r") as file:
    source_code = file.read()

# Compile the contract
compiled_sol = compile_standard(
    {
        "language": "Solidity",
        "sources": {
            "IdentityRegistry.sol": {"content": source_code}
        },
        "settings": {
            "outputSelection": {
                "*": {
                    "*": ["abi", "metadata", "evm.bytecode", "evm.sourceMap"]
                }
            }
        },
    },
    solc_version="0.8.0",
)

# Save to build directory
os.makedirs("build", exist_ok=True)
with open("build/IdentityRegistry.json", "w") as f:
    json.dump(compiled_sol["contracts"]["IdentityRegistry.sol"]["IdentityRegistry"], f)

print("✅ Contract compiled successfully and saved to build/IdentityRegistry.json")
