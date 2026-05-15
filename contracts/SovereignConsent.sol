// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

/**
 * @title SovereignConsent
 * @dev Manages programmable consent and data licensing for Sovereign-IQ.
 */
contract SovereignConsent {
    
    struct Permission {
        bool isActive;
        uint256 expiry;
        string scope; // e.g., "fitness:read", "health:anonymized"
        uint256 rewardRate; // SIQ tokens per access
    }

    // Mapping: Owner DID -> Grantee DID -> Permission
    mapping(string => mapping(string => Permission)) private permissions;
    
    // Mapping: Owner DID -> Total Earned
    mapping(string => uint256) public earnings;

    event ConsentGranted(string indexed owner, string indexed grantee, string scope, uint256 expiry);
    event ConsentRevoked(string indexed owner, string indexed grantee);
    event RewardPaid(string indexed owner, string indexed grantee, uint256 amount);

    /**
     * @dev Grant access to a specific entity.
     */
    function grantConsent(
        string memory ownerDid,
        string memory granteeDid,
        string memory scope,
        uint256 duration,
        uint256 rate
    ) public {
        permissions[ownerDid][granteeDid] = Permission({
            isActive: true,
            expiry: block.timestamp + duration,
            scope: scope,
            rewardRate: rate
        });
        
        emit ConsentGranted(ownerDid, granteeDid, scope, block.timestamp + duration);
    }

    /**
     * @dev Revoke access instantly.
     */
    function revokeConsent(string memory ownerDid, string memory granteeDid) public {
        permissions[ownerDid][granteeDid].isActive = false;
        emit ConsentRevoked(ownerDid, granteeDid);
    }

    /**
     * @dev Check if an entity has valid consent.
     */
    function hasConsent(string memory ownerDid, string memory granteeDid) public view returns (bool) {
        Permission memory p = permissions[ownerDid][granteeDid];
        return p.isActive && block.timestamp < p.expiry;
    }

    /**
     * @dev Process payment for data access (Simplified).
     */
    function recordAccess(string memory ownerDid, string memory granteeDid) public {
        require(hasConsent(ownerDid, granteeDid), "No valid consent found");
        Permission memory p = permissions[ownerDid][granteeDid];
        
        earnings[ownerDid] += p.rewardRate;
        emit RewardPaid(ownerDid, granteeDid, p.rewardRate);
    }
}
