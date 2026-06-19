import hashlib
import json
import time

class Block:
    def __init__(self, index, transactions, prev_hash):
        self.index        = index
        self.timestamp    = time.time()
        self.transactions = transactions
        self.prev_hash    = prev_hash
        self.nonce        = 0
        self.hash         = self.compute_hash()

    def compute_hash(self):
        block_data = json.dumps({
            "index":        self.index,
            "timestamp":    self.timestamp,
            "transactions": self.transactions,
            "prev_hash":    self.prev_hash,
            "nonce":        self.nonce,
        }, sort_keys=True)
        return hashlib.sha256(block_data.encode()).hexdigest()

    def mine(self, difficulty=4):
        """Find a nonce that makes the hash start with `difficulty` zeros."""
        target = "0" * difficulty
        while not self.hash.startswith(target):
            self.nonce += 1
            self.hash = self.compute_hash()
        return self.hash