import hashlib
import json

def generate_hash(transaction):
    transaction_string = json.dumps(transaction, sort_keys=True)
    return hashlib.sha256(transaction_string.encode()).hexdigest()
