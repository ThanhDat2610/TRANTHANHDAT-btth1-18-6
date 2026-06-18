from abc import ABC, abstractmethod
class BaseAccount(ABC):
    bank_name = "Vietcombank"
    def __init__(self, acc_num, owner):
        self.acc_num = acc_num
        self.owner = owner.strip().upper()
        self._balance = 0
    @property
    def balance(self):
        return self._balance
    @abstractmethod
    def deposit(self, money):
        pass
    @abstractmethod
    def withdraw(self, money):
        pass
    def __add__(self, other):
        if not isinstance(other, BaseAccount):
            return NotImplemented
        return self.balance + other.balance
    def __lt__(self, other):
        if not isinstance(other, BaseAccount):
            return NotImplemented
        return self.balance < other.balance
    @staticmethod
    def validate_account_number(acc_num):
        return acc_num.isdigit() and len(acc_num) == 10
    @classmethod
    def update_bank_name(cls, new_name):
        cls.bank_name = new_name
class SavingsAccount(BaseAccount):
    def __init__(self, acc_num, owner, rate):
        super().__init__(acc_num, owner)
        self.rate = rate
    def deposit(self, money):
        self._balance += money
    def withdraw(self, money):
        fee = money * 0.02
        total = money + fee
        if total > self._balance:
            print("Khong du so du")
            return
        self._balance -= total
        print(f"Phi rut truoc han: {fee}")
    def apply_interest(self):
        lai = self._balance * self.rate
        self._balance += lai
        print(f"Da cong lai: {lai}")
class CreditAccount(BaseAccount):
    def __init__(self, acc_num, owner, limit_money):
        super().__init__(acc_num, owner)
        self.limit_money = limit_money
    def deposit(self, money):
        self._balance += money
    def withdraw(self, money):
        if self._balance - money < -self.limit_money:
            print("Vuot qua han muc thau chi")
            return
        self._balance -= money
class DigitalPremiumMixin:
    def cashback_reward(self, money):
        if money > 5000000:
            bonus = money * 0.01
            self._balance += bonus
            print(f"Hoan tien: {bonus}")
class HybridAccount(SavingsAccount, DigitalPremiumMixin):
    pass
class VNPayGateway:
    def execute_pay(self, account, money):
        account.withdraw(money)
        print("Thanh toan qua VNPay thanh cong")
class ViettelMoneyGateway:
    def execute_pay(self, account, money):
        account.withdraw(money)
        print("Thanh toan qua Viettel Money thanh cong")
def process_payment(gateway, account, money):
    try:
        gateway.execute_pay(account, money)
    except AttributeError:
        print("Cong thanh toan khong hop le")
accounts = []
current_account = None
while True:
    print("""
===== VIETCOMBANK DIGIBANK =====
1. Mo tai khoan
2. Xem thong tin
3. Nap / Rut tien
4. Tinh lai
5. So sanh tai khoan
6. Thanh toan hoa don
7. Thoat
""")
    try:
        choice = int(input("Chon: "))
    except:
        print("Nhap lai")
        continue
    match choice:
        case 1:
            print("""
1. Savings
2. Credit
3. Hybrid
""")
            acc_type = input("Loai tai khoan: ")
            acc_num = input("So tai khoan: ")
            if not BaseAccount.validate_account_number(acc_num):
                print("So tai khoan khong hop le")
                continue
            owner = input("Ten chu tai khoan: ")
            if acc_type == "1":
                rate = float(input("Lai suat: "))
                acc = SavingsAccount(acc_num, owner, rate)
            elif acc_type == "2":
                limit_money = float(input("Han muc tin dung: "))
                acc = CreditAccount(acc_num, owner, limit_money)
            elif acc_type == "3":
                rate = float(input("Lai suat: "))
                acc = HybridAccount(acc_num, owner, rate)
            else:
                print("Khong hop le")
                continue
            accounts.append(acc)
            current_account = acc
            print("Mo tai khoan thanh cong")
        case 2:
            if current_account is None:
                print("Chua co tai khoan")
                continue
            print("Ngan hang:", current_account.bank_name)
            print("So TK:", current_account.acc_num)
            print("Chu TK:", current_account.owner)
            print("So du:", current_account.balance)
            print("MRO:")
            for x in current_account.__class__.mro():
                print(x.__name__)
        case 3:
            if current_account is None:
                print("Chua co tai khoan")
                continue
            print("1. Nap tien")
            print("2. Rut tien")
            action = input("Chon: ")
            money = float(input("Nhap so tien: "))
            if action == "1":
                current_account.deposit(money)
                if isinstance(current_account, HybridAccount):
                    current_account.cashback_reward(money)
            elif action == "2":
                current_account.withdraw(money)
            print("So du:", current_account.balance)
        case 4:
            if isinstance(current_account, (SavingsAccount, HybridAccount)):
                current_account.apply_interest()
                print("So du moi:", current_account.balance)
            else:
                print("Tai khoan nay khong ho tro tinh lai")
        case 5:
            if len(accounts) < 2:
                print("Can it nhat 2 tai khoan")
                continue
            print("Danh sach tai khoan:")
            for i in range(len(accounts)):
                print(i, accounts[i].owner)
            try:
                idx = int(input("Chon tai khoan de so sanh: "))
                other = accounts[idx]
                print("Tong so du:", current_account + other)
                if current_account < other:
                    print("Tai khoan hien tai it tien hon")
                else:
                    print("Tai khoan hien tai nhieu tien hon hoac bang")
            except:
                print("Loi")
        case 6:
            if current_account is None:
                print("Chua co tai khoan")
                continue
            print("""
1. VNPay
2. Viettel Money
""")
            c = input("Chon cong thanh toan: ")
            money = float(input("Nhap so tien hoa don: "))
            if c == "1":
                process_payment(VNPayGateway(), current_account, money)
            elif c == "2":
                process_payment(ViettelMoneyGateway(), current_account, money)
            print("So du:", current_account.balance)
        case 7:
            print("Tam biet")
            break
        case _:
            print("Lua chon khong hop le")