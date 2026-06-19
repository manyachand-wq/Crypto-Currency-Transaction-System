from transaction import create_transaction
from hashing import generate_hash

sender = input("Enter Sender Name: ")
receiver = input("Enter Receiver Name: ")
amount = input("Enter Amount: ")

transaction = create_transaction(sender, receiver, amount)

# Generate hash
transaction_hash = generate_hash(transaction)

print("\nTransaction Created Successfully!")
print("Transaction Data:", transaction)
print("Transaction Hash:", transaction_hash)
