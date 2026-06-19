from flask import Flask, render_template, request, redirect
from blockchain import Blockchain   # NEW

app = Flask(__name__)

bc = Blockchain()   # REPLACE ledger

@app.route("/", methods=["GET", "POST"])
def home():
    status = None

    if request.method == "POST":
        sender = request.form["sender"]
        receiver = request.form["receiver"]
        amount = request.form["amount"]

        # Add transaction
        bc.add_transaction(sender, receiver, amount)

        # Mine block
        block = bc.mine_block()

        status = "Block Mined Successfully"
# valid tempered column
    verified_chain = []

    for i, block in enumerate(bc.chain):
        recalculated_hash = block.compute_hash()       
        if recalculated_hash == block.hash:
            block_status = "Valid"
        else:
            block_status = "Tampered"

    # Check chain linking (except first block)
        if i > 0 and block.prev_hash != bc.chain[i-1].hash:
            block_status = "Tampered"

    verified_chain.append({
        "block": block,
        "status": block_status
    })

    return render_template("index.html",
                       chain=verified_chain,
                       status=status)
   
# VERIFY FULL CHAIN
@app.route("/verify")
def verify():
    valid = bc.is_valid()
    return render_template("verify.html", valid=valid)

# SIMULATE TAMPERING
@app.route("/tamper", methods=["POST"])
def tamper():
    if len(bc.chain) > 1:
        # Modify second block transaction
        bc.chain[1].transactions[0]["amount"] = "9999"
    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)