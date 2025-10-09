# DPKI DApp - Decentralized Public Key Infrastructure

A blockchain-based application for managing public key registrations using Ethereum smart contracts.

## 📋 Prerequisites

Before running this application, make sure you have:

1. **Python 3.7 or higher** installed
2. **Node.js and npm** (for Ganache CLI)
3. **Git** (to clone the repository)

## 🚀 Step-by-Step Setup Guide

### 1. Clone the Repository
```bash
git clone <repository-url>
cd dpki_dapp
```
 
### 2. Set Up Python Virtual Environment
```bash
# Create virtual environment
python -m venv venv

# Activate virtual  environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
```

### 3. Install Python Dependencies
```bash
pip install py-solc-x web3
```

### 4. Install and Start Ganache
```bash
# Install Ganache CLI globally
npm install -g ganache-cli

# Start Ganache on port 8545 (keep this terminal open)
ganache-cli --port 8545
```

**Important:** Keep the Ganache terminal running throughout the entire process. You should see output like:
```
Ganache CLI v6.12.2 (ganache-core: 2.13.2)

Available Accounts
==================
(0) 0x7A56C0DD05f15C2B09CEb9ea232b43908a18600d (100 ETH)
(1) 0x123... (100 ETH)
...

Listening on 127.0.0.1:8545
```

### 5. Compile the Smart Contract
```bash
# From the project root directory
python compile_contract.py
```

You should see: `Contract compiled successfully and saved to build/IdentityRegistry.json`

### 6. Run the DApp
```bash
# Navigate to the python directory
cd python

# Run the application
python app.py
```

## 🎯 Using the Application

When you run the app successfully, you'll see:
```
✅ Contract deployed at 0x...

=== DPKI Registry ===
1. Register new user
2. Get public key
3. Exit
Select:
```

### Available Operations:

1. **Register new user**: 
   - Enter a username
   - Enter a public key (can be any string for testing)
   - The app will register the user on the blockchain

2. **Get public key**:
   - Enter a username
   - The app will retrieve and display the public key and owner address

3. **Exit**: Quit the application

### Example Usage:
```
Select: 1
Username: alice
Public Key: ssh-rsa AAAAB3NzaC1yc2EAAAADAQABAAABgQ...
👤 Registered alice with public key ssh-rsa AAAAB3NzaC1yc2EAAAADAQABAAABgQ...

Select: 2
Username: alice
🔑 alice → ssh-rsa AAAAB3NzaC1yc2EAAAADAQABAAABgQ... (owner: 0x7A56C0DD05f15C2B09CEb9ea232b43908a18600d)
```

## 📁 Project Structure
```
dpki_dapp/
├── contracts/
│   └── IdentityRegistry.sol    # Smart contract source code
├── python/
│   └── app.py                  # Main application
├── build/
│   └── IdentityRegistry.json   # Compiled contract (generated)
├── compile_contract.py         # Contract compilation script
├── requirements.txt            # Python dependencies
└── README.md                   # This file
```

## 🔧 Troubleshooting

### Common Issues:

**1. "Cannot connect to blockchain"**
- Make sure Ganache is running on port 8545
- Check that no firewall is blocking the connection
- Verify the Ganache terminal shows "Listening on 127.0.0.1:8545"

**2. "ModuleNotFoundError: No module named 'web3'"**
- Make sure your virtual environment is activated
- Run: `pip install py-solc-x web3`

**3. "Contract compilation failed"**
- Make sure you're in the project root directory when running `compile_contract.py`
- Check that the `contracts/IdentityRegistry.sol` file exists

**4. "FileNotFoundError: IdentityRegistry.json"**
- Make sure you ran `python compile_contract.py` first
- Check that the `build/IdentityRegistry.json` file was created

**5. "No accounts available"**
- Restart Ganache CLI
- Make sure Ganache created test accounts (you should see them listed when Ganache starts)

### Reset Everything:
If you encounter persistent issues:
1. Stop Ganache (Ctrl+C)
2. Delete the `build/` folder
3. Restart Ganache: `ganache-cli --port 8545`
4. Recompile: `python compile_contract.py`
5. Run the app: `cd python && python app.py`

## 🌐 Network Information

- **Blockchain**: Local Ethereum (Ganache)
- **Port**: 8545
- **Network ID**: 1337 (Ganache default)
- **Gas Limit**: Unlimited (Ganache default)

## 📝 Notes for Development

- Each time you run the app, a new contract is deployed
- User data persists only for the current session
- All transactions are free (using Ganache test ETH)
- The app connects to the first available account in Ganache

## 🔒 Security Notice

This is a demonstration project for educational purposes. In a production environment, consider:
- Input validation and sanitization
- Access controls and permissions
- Proper key management
- Network security measures
