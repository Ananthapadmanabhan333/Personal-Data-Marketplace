from fastapi import FastAPI, HTTPException, Depends
from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime
import uuid

app = FastAPI(title="Sovereign-IQ Backend", version="1.0.0")

# --- Models ---

class DataRequest(BaseModel):
    buyer_did: str
    data_type: str
    purpose: str
    price_offer: float
    expiration: datetime

class ConsentPolicy(BaseModel):
    owner_did: str
    grantee_did: str
    scope: str
    expires_at: datetime

class MarketplaceListing(BaseModel):
    listing_id: str
    owner_did: str
    data_category: str
    price: float
    metadata_hash: str

# --- Mock Database ---
marketplace_db = []
consent_db = {}

# --- Endpoints ---

@app.get("/")
async def root():
    return {"message": "Welcome to Sovereign-IQ: The Decentralized Data Economy"}

@app.post("/listings", response_model=MarketplaceListing)
async def create_listing(listing: MarketplaceListing):
    """Publish a new data listing to the marketplace."""
    marketplace_db.append(listing)
    return listing

@app.get("/listings", response_model=List[MarketplaceListing])
async def get_listings(category: Optional[str] = None):
    """Retrieve available data listings."""
    if category:
        return [l for l in marketplace_db if l.data_category == category]
    return marketplace_db

@app.post("/consent")
async def grant_consent(policy: ConsentPolicy):
    """Grant programmable consent for data access."""
    key = f"{policy.owner_did}:{policy.grantee_did}"
    consent_db[key] = policy
    return {"status": "Consent granted", "policy_id": str(uuid.uuid4())}

@app.get("/consent/{owner_did}/{grantee_did}")
async def check_consent(owner_did: str, grantee_did: str):
    """Verify if valid consent exists for data access."""
    key = f"{owner_did}:{grantee_did}"
    policy = consent_db.get(key)
    if not policy or policy.expires_at < datetime.now():
        raise HTTPException(status_code=403, detail="Access denied: No valid consent")
    return {"status": "Access granted", "scope": policy.scope}

@app.post("/exchange/request")
async def request_data_access(request: DataRequest):
    """Initiate a data purchase/license request."""
    # Logic to notify the owner and trigger smart contract escrow
    return {"status": "Request sent", "request_id": str(uuid.uuid4())}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
