


from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel
from typing import Dict

app = FastAPI()

# Fake dictionary database for users and their balances
users: Dict[str, Dict[str, float]] = {
    "Aliza": {"balance": 1000.0},
    "Safa": {"balance": 500.0},
    "Sobia": {"balance": 2000.0},
}

class TransferRequest(BaseModel):
    sender: str
    recipient: str
    amount: float

@app.get("/")
async def read_root():
    return {"message": "Welcome to the Mini-Bank API"}

@app.get("/users")
async def get_users():
    return {"users": users}

@app.post("/bank-transfer")
async def bank_transfer(request: TransferRequest):
    sender = request.sender
    recipient = request.recipient
    amount = request.amount

    if sender not in users:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Sender '{sender}' not found."
        )
    if recipient not in users:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Recipient '{recipient}' not found."
        )
    if sender == recipient:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Sender and recipient cannot be the same."
        )

    if users[sender]["balance"] < amount:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Sender '{sender}' has insufficient balance. Available: {users[sender]['balance']}"
        )
    if amount <= 0:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Transfer amount must be positive."
        )

    users[sender]["balance"] -= amount
    users[recipient]["balance"] += amount

    return {
        "message": f"Transfer of {amount} from {sender} to {recipient} successful.",
        "sender_new_balance": users[sender]["balance"],
        "recipient_new_balance": users[recipient]["balance"]
    }

