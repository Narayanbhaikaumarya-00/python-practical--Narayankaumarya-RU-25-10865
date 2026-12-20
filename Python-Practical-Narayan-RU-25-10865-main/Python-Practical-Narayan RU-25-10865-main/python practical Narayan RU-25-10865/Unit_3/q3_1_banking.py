# Name: Piyush Kumar | Roll No: RU-25-10964 | Unit: 3 | Question: 3.1
class BankAccount:
    total_accounts = 0
    interest_rate = 4.0

    def __init__(self, acc_no, balance=0):
        self._acc_no = acc_no
        self.__balance = balance
        self.history = [f"Opened with {balance}"]
        BankAccount.total_accounts += 1

    def deposit(self, amt):
        if amt > 0:
            self.__balance += amt
            self.history.append(f"Deposited {amt}")

    def withdraw(self, amt):
        if amt <= self.__balance:
            self.__balance -= amt
            self.history.append(f"Withdrew {amt}")
            return True
        print("Insufficient balance")
        return False

    def transfer(self, other, amt):
        if self.withdraw(amt):
            other.deposit(amt)
            self.history.append(f"Transferred {amt} to {other._acc_no}")

    def get_balance(self):
        return self.__balance

    @classmethod
    def update_rate(cls, rate):
        cls.interest_rate = rate

    @staticmethod
    def is_valid_acc(acc_no):
        return acc_no.isdigit() and len(acc_no) >= 4

accounts = {}
while True:
    print("\n1.Create 2.Deposit 3.Withdraw 4.Transfer 5.Show 6.Rate 7.Exit")
    ch = input("Choice: ")
    if ch == "7":
        break
    elif ch == "1":
        no = input("Account No (4+ digits): ")
        if BankAccount.is_valid_acc(no):
            bal = float(input("Initial balance: "))
            accounts[no] = BankAccount(no, bal)
            print("Created. Total accounts:", BankAccount.total_accounts)
        else:
            print("Invalid account number")
    elif ch == "2":
        no = input("Account No: ")
        if no in accounts:
            accounts[no].deposit(float(input("Amount: ")))
    elif ch == "3":
        no = input("Account No: ")
        if no in accounts:
            accounts[no].withdraw(float(input("Amount: ")))
    elif ch == "4":
        a, b = input("From Acc: "), input("To Acc: ")
        if a in accounts and b in accounts:
            accounts[a].transfer(accounts[b], float(input("Amount: ")))
    elif ch == "5":
        no = input("Account No: ")
        if no in accounts:
            print("Balance:", accounts[no].get_balance(), "| History:", accounts[no].history)
    elif ch == "6":
        BankAccount.update_rate(float(input("New rate %: ")))
        print("Updated rate:", BankAccount.interest_rate)
