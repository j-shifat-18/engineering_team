from accounts import Account
import gradio as gr

account = None

def create_account(username, initial_deposit):
    global account
    account = Account(username, float(initial_deposit))
    return f"Account created for {username} with an initial deposit of {initial_deposit}"

def deposit_funds(amount):
    global account
    account.deposit(float(amount))
    return f"Deposited: {amount}. New balance: {account.balance}"

def withdraw_funds(amount):
    global account
    try:
        account.withdraw(float(amount))
        return f"Withdrew: {amount}. New balance: {account.balance}"
    except ValueError as e:
        return str(e)

def buy_shares(symbol, quantity):
    global account
    try:
        account.buy_shares(symbol, int(quantity))
        return f"Bought {quantity} shares of {symbol}. New balance: {account.balance}"
    except ValueError as e:
        return str(e)

def sell_shares(symbol, quantity):
    global account
    try:
        account.sell_shares(symbol, int(quantity))
        return f"Sold {quantity} shares of {symbol}. New balance: {account.balance}"
    except ValueError as e:
        return str(e)

def portfolio_value():
    global account
    return f"Total portfolio value: {account.calculate_portfolio_value()}"

def profit_loss():
    global account
    return f"Profit/Loss: {account.get_profit_loss()}"

def holdings():
    global account
    return str(account.get_holdings())

def transactions():
    global account
    return str(account.list_transactions())

with gr.Blocks() as demo:
    gr.Markdown("## Trading Account Management System")
    
    with gr.Tab("Account"):
        username = gr.Textbox(label="Username")
        initial_deposit = gr.Number(label="Initial Deposit", value=0, step=1)
        create_btn = gr.Button("Create Account")
        create_output = gr.Textbox(interactive=False)
        create_btn.click(create_account, inputs=[username, initial_deposit], outputs=create_output)

    with gr.Tab("Deposit"):
        deposit_amount = gr.Number(label="Amount to Deposit", value=0, step=1)
        deposit_btn = gr.Button("Deposit Funds")
        deposit_output = gr.Textbox(interactive=False)
        deposit_btn.click(deposit_funds, inputs=deposit_amount, outputs=deposit_output)

    with gr.Tab("Withdraw"):
        withdraw_amount = gr.Number(label="Amount to Withdraw", value=0, step=1)
        withdraw_btn = gr.Button("Withdraw Funds")
        withdraw_output = gr.Textbox(interactive=False)
        withdraw_btn.click(withdraw_funds, inputs=withdraw_amount, outputs=withdraw_output)

    with gr.Tab("Buy Shares"):
        buy_symbol = gr.Textbox(label="Share Symbol (e.g. AAPL)")
        buy_quantity = gr.Number(label="Quantity to Buy", value=1, step=1)
        buy_btn = gr.Button("Buy Shares")
        buy_output = gr.Textbox(interactive=False)
        buy_btn.click(buy_shares, inputs=[buy_symbol, buy_quantity], outputs=buy_output)

    with gr.Tab("Sell Shares"):
        sell_symbol = gr.Textbox(label="Share Symbol (e.g. AAPL)")
        sell_quantity = gr.Number(label="Quantity to Sell", value=1, step=1)
        sell_btn = gr.Button("Sell Shares")
        sell_output = gr.Textbox(interactive=False)
        sell_btn.click(sell_shares, inputs=[sell_symbol, sell_quantity], outputs=sell_output)

    with gr.Tab("Portfolio Value"):
        value_btn = gr.Button("Calculate Portfolio Value")
        value_output = gr.Textbox(interactive=False)
        value_btn.click(portfolio_value, outputs=value_output)

    with gr.Tab("Profit/Loss"):
        profit_btn = gr.Button("Calculate Profit/Loss")
        profit_output = gr.Textbox(interactive=False)
        profit_btn.click(profit_loss, outputs=profit_output)

    with gr.Tab("Holdings"):
        holdings_btn = gr.Button("View Holdings")
        holdings_output = gr.Textbox(interactive=False)
        holdings_btn.click(holdings, outputs=holdings_output)

    with gr.Tab("Transactions"):
        transactions_btn = gr.Button("List Transactions")
        transactions_output = gr.Textbox(interactive=False)
        transactions_btn.click(transactions, outputs=transactions_output)

demo.launch()