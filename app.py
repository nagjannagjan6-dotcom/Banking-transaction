from flask import Flask, request, jsonify
from models import db, Account

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "mysql+pymysql://root:root@localhost/flask_db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
db.init_app(app)
# app.json.sort_keys = False

with app.app_context():
    db.create_all()
# In-memory storage
accounts = {}
account_counter = 1001

# 1. Create Account
@app.route('/create_account', methods=['POST'])
def create_account():
    data = request.get_json()

    new_account = Account(
        name=data['name'],
        dob=data['dob'],
        gender=data['gender'],
        phone_no=data['phone_no'],
        email=data['email'],
        account_type=data['account_type'],
        balance=data.get('initial_deposit', 0)
    )

    db.session.add(new_account)
    db.session.commit()

    return jsonify({
        "message": "Account Created Successfully",
        "account_no": new_account.account_no,
        "balance": new_account.balance
    })


# 2. Deposit
@app.route('/deposit', methods=['POST'])
def deposit():
    data = request.get_json()

    account = Account.query.get(data['account_no'])

    if not account:
        return jsonify({"message": "Account Not Found"}), 404

    account.balance += data['amount']
    db.session.commit()

    return jsonify({
        "message": "Deposit Successful",
        "current_balance": account.balance
    })


# 3. Withdraw
@app.route('/withdraw', methods=['POST'])
def withdraw():
    data = request.get_json()

    account = Account.query.get(data['account_no'])

    if not account:
        return jsonify({"message": "Account Not Found"}), 404

    if account.balance < data['amount']:
        return jsonify({"message": "Insufficient Balance"}), 400

    account.balance -= data['amount']
    db.session.commit()

    return jsonify({
        "message": "Withdrawal Successful",
        "current_balance": account.balance
    })

# 4. Check Balance
@app.route('/balance/<int:account_no>')
def check_balance(account_no):

    account = Account.query.get(account_no)

    if not account:
        return jsonify({"message": "Account Not Found"}), 404

    return jsonify({
        "account_no": account.account_no,
        "name": account.name,
        "balance": account.balance
    })

#5.Account Details

@app.route('/account_details/<int:account_no>', methods=['GET'])
def account_details(account_no):

    if account_no not in accounts:
        return jsonify({"message": "Account Not Found"}), 404

    return jsonify({
        "account_no": account_no,
        "name": accounts[account_no]["name"],
        "dob": accounts[account_no]["dob"],
        "gender": accounts[account_no]["gender"],
        "phone_no": accounts[account_no]["phone_no"],
        "email": accounts[account_no]["email"],
        "account_type": accounts[account_no]["account_type"],
        "balance": accounts[account_no]["balance"]
    })


if __name__ == '__main__':
    app.run(debug=True)