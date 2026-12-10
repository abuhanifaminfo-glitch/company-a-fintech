import unittest
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import app
class TestFintechCompanyApplication(unittest.TestCase):

    def test_calculate_balance(self):
        app.transaction = [
            {
                "transaction_id": "TXN001",
                "type": "deposit",
                "amount": 1000.00,
                "description": "Initial Deposit"
            },
            {
                "transaction_id": "TXN002",
                "type": "withdrawal",
                "amount": 200.00,
                "description": "ATM Withdrawal"
            }
        ]

        balance = app.calculate_balance()
        self.assertEqual(balance, 800.00)

    def test_deposit(self):
        app.transaction = [
            {
                "transaction_id": "TXN003",
                "type": "deposit",
                "amount": 500.00,
                "description": "Test Deposit"
            }
        ]

        balance = app.calculate_balance()
        self.assertEqual(balance, 500.00)

    def test_withdrawal(self):
        app.transaction = [
            {
                "transaction_id": "TXN004",
                "type": "deposit",
                "amount": 1000.00,
                "description": "Initial Deposit"
            },
            {
                "transaction_id": "TXN005",
                "type": "withdrawal",
                "amount": 300.00,
                "description": "Test Withdrawal"
            }
        ]

        balance = app.calculate_balance()
        self.assertEqual(balance, 700.00)
if __name__ == "__main__":
    unittest.main()