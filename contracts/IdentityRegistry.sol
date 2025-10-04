// SPDX-License-Identifier: MIT
pragma solidity ^0.8.0;

contract IdentityRegistry {
    struct User {
        address addr;
        string publicKey;
        bool exists;
    }

    mapping(string => User) private users;

    event UserRegistered(string username, address userAddress, string publicKey);

    function registerUser(string memory _username, string memory _publicKey) public {
        require(!users[_username].exists, "Username already registered");

        users[_username] = User({
            addr: msg.sender,
            publicKey: _publicKey,
            exists: true
        });

        emit UserRegistered(_username, msg.sender, _publicKey);
    }

    function getPublicKey(string memory _username) public view returns (string memory, address) {
        require(users[_username].exists, "User not found");
        User memory u = users[_username];
        return (u.publicKey, u.addr);
    }

    function userExists(string memory _username) public view returns (bool) {
        return users[_username].exists;
    }
}
