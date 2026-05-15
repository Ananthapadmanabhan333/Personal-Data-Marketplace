import { ethers } from 'ethers';

// This is a template for the SovereignConsent contract ABI
const CONTRACT_ABI = [
  "function grantConsent(string ownerDid, string granteeDid, string scope, uint256 duration, uint256 rate) public",
  "function revokeConsent(string ownerDid, string granteeDid) public",
  "function hasConsent(string ownerDid, string granteeDid) public view returns (bool)",
  "event ConsentGranted(string indexed owner, string indexed grantee, string scope, uint256 expiry)"
];

const CONTRACT_ADDRESS = "0xYourContractAddressHere";

export class BlockchainService {
  private provider: ethers.BrowserProvider | null = null;
  private contract: ethers.Contract | null = null;

  constructor() {
    if (typeof window !== 'undefined' && (window as any).ethereum) {
      this.provider = new ethers.BrowserProvider((window as any).ethereum);
    }
  }

  async connect() {
    if (!this.provider) throw new Error("No Web3 provider found");
    const signer = await this.provider.getSigner();
    this.contract = new ethers.Contract(CONTRACT_ADDRESS, CONTRACT_ABI, signer);
    return await signer.getAddress();
  }

  async grantConsent(granteeDid: string, scope: string, durationDays: number, rateSIQ: number) {
    if (!this.contract) throw new Error("Contract not initialized");
    const durationSeconds = durationDays * 24 * 60 * 60;
    const tx = await this.contract.grantConsent(
      "did:siq:me", // My DID
      granteeDid,
      scope,
      durationSeconds,
      ethers.parseEther(rateSIQ.toString())
    );
    await tx.wait();
    return tx.hash;
  }

  async checkConsent(ownerDid: string, granteeDid: string): Promise<boolean> {
    if (!this.contract) return false;
    return await this.contract.hasConsent(ownerDid, granteeDid);
  }
}
