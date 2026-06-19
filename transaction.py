from datetime import datetime

def create_transaction(sender, receiver, amount):
    transaction = {
        "sender": sender,
        "receiver": receiver,
        "amount": amount,
        "timestamp": str(datetime.now())
    }
    return transaction
