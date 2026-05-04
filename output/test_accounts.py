import unittest
from accounts import Account, get_share_price

class TestAccount(unittest.TestCase):

    def setUp(self):
        self.account = Account("test_user", 1000.00)

    def test_initialization(self):
        self.assertEqual(self.account.username, "test_user")
        self.assertEqual(self.account.balance, 1000.00)
        self.assertEqual(self.account.holdings, {})
        self.assertEqual(self.account.transactions, [])

    def test_initial_deposit_invalid(self):
        with self.assertRaises(ValueError):
            Account("test_user", 0)
        with self.assertRaises(ValueError):
            Account("test_user", -100)

    def test_deposit(self):
        self.account.deposit(500)
        self.assertEqual(self.account.balance, 1500.00)
        self.assertEqual(len(self.account.transactions), 1)

    def test_deposit_invalid(self):
        with self.assertRaises(ValueError):
            self.account.deposit(0)
        with self.assertRaises(ValueError):
            self.account.deposit(-100)

    def test_withdraw(self):
        self.account.withdraw(300)
        self.assertEqual(self.account.balance, 700.00)
        self.assertEqual(len(self.account.transactions), 1)

    def test_withdraw_invalid(self):
        with self.assertRaises(ValueError):
            self.account.withdraw(0)
        with self.assertRaises(ValueError):
            self.account.withdraw(-100)
        with self.assertRaises(ValueError):
            self.account.withdraw(2000)

    def test_buy_shares(self):
        self.account.buy_shares("AAPL", 2)
        self.assertEqual(self.account.balance, 700.00)
        self.assertEqual(self.account.holdings["AAPL"], 2)
        self.assertEqual(len(self.account.transactions), 1)

    def test_buy_shares_invalid(self):
        with self.assertRaises(ValueError):
            self.account.buy_shares("AAPL", 0)
        with self.assertRaises(ValueError):
            self.account.buy_shares("AAPL", -1)
        with self.assertRaises(ValueError):
            self.account.buy_shares("AAPL", 10)

    def test_sell_shares(self):
        self.account.buy_shares("AAPL", 2)
        self.account.sell_shares("AAPL", 1)
        self.assertEqual(self.account.balance, 850.00)
        self.assertEqual(self.account.holdings["AAPL"], 1)
        self.assertEqual(len(self.account.transactions), 2)

    def test_sell_shares_invalid(self):
        with self.assertRaises(ValueError):
            self.account.sell_shares("AAPL", 0)
        with self.assertRaises(ValueError):
            self.account.sell_shares("AAPL", -1)
        with self.assertRaises(ValueError):
            self.account.sell_shares("AAPL", 3)

    def test_calculate_portfolio_value(self):
        self.account.deposit(100)
        self.account.buy_shares("AAPL", 2)
        self.assertEqual(self.account.calculate_portfolio_value(), 700.00 + (150.00 * 2))

    def test_get_holdings(self):
        self.account.buy_shares("AAPL", 3)
        self.assertEqual(self.account.get_holdings(), {"AAPL": 3})

    def test_get_profit_loss(self):
        self.assertEqual(self.account.get_profit_loss(), 0.00)
        self.account.deposit(500)
        self.account.buy_shares("AAPL", 2)
        self.assertAlmostEqual(self.account.get_profit_loss(), (500.00 + (150.00 * 2)) - 1000.00)

    def test_list_transactions(self):
        self.account.deposit(100)
        transactions = self.account.list_transactions()
        self.assertEqual(len(transactions), 1)
        self.assertEqual(transactions[0]['type'], 'deposit')

if __name__ == '__main__':
    unittest.main()