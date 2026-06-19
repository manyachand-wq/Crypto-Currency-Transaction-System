from block import Block

class Blockchain:
    DIFFICULTY = 4

    def __init__(self):
        self.chain = [self._genesis()]
        self.pending_transactions = []

    def _genesis(self):
        return Block(0, [], "0000")

    @property
    def last_block(self):
        return self.chain[-1]

    def add_transaction(self, sender, receiver, amount):
        self.pending_transactions.append({
            "sender": sender, "receiver": receiver, "amount": amount
        })

    def mine_block(self):
        """Bundle pending transactions into a new mined block."""
        block = Block(
            index=len(self.chain),
            transactions=self.pending_transactions,
            prev_hash=self.last_block.hash,
        )
        block.mine(self.DIFFICULTY)
        self.chain.append(block)
        self.pending_transactions = []
        return block

    def is_valid(self):
        """Verify every block's hash and prev_hash linkage."""
        for i in range(1, len(self.chain)):
            curr, prev = self.chain[i], self.chain[i - 1]
            if curr.hash != curr.compute_hash():
                return False          # block was tampered
            if curr.prev_hash != prev.hash:
                return False          # chain is broken
        return True