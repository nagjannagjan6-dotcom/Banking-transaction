from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class Account(db.Model):
    __tablename__ = "accounts"

    account_no = db.Column(db.Integer, primary_key=True, autoincrement=True)
    name = db.Column(db.String(100), nullable=False)
    dob = db.Column(db.String(20), nullable=False)
    gender = db.Column(db.String(10), nullable=False)
    phone_no = db.Column(db.String(15), nullable=False, unique=True)
    email = db.Column(db.String(100), nullable=False, unique=True)
    account_type = db.Column(db.String(20), nullable=False)
    balance = db.Column(db.Float, default=0.0)

    def to_dict(self):
        return {
            "account_no": self.account_no,
            "name": self.name,
            "dob": self.dob,
            "gender": self.gender,
            "phone_no": self.phone_no,
            "email": self.email,
            "account_type": self.account_type,
            "balance": self.balance
        }