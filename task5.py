class BankAccount:
    def __init__(self, owner_name, initial_balance):
        if initial_balance < 1000:
            raise ValueError("Начальный баланс должен быть не менее 1000")
        self.owner_name = owner_name
        self.balance = initial_balance
    
    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Сумма для пополнения должна быть положительной")
        self.balance += amount
    
    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Сумма для снятия должна быть положительной")
        if amount > self.balance:
            raise ValueError("Недостаточно средств на счете")
        self.balance -= amount
    
    def transfer(self, other_account, amount):
        if not isinstance(other_account, BankAccount):
            raise ValueError("Счет получателя не существует")
        if amount <= 0:
            raise ValueError("Сумма перевода должна быть положительной")
        if amount > self.balance:
            raise ValueError("Недостаточно средств для перевода")
        
        self.balance -= amount
        other_account.balance += amount
    
    def get_balance(self):
        return self.balance

# Пример использования
try:
    acc1 = BankAccount("Иван", 2000)
    acc2 = BankAccount("Мария", 3000)
    
    acc1.deposit(500)
    acc1.withdraw(200)
    acc1.transfer(acc2, 1000)
    
    print(f"Баланс Ивана: {acc1.get_balance()}")  # 1300
    print(f"Баланс Марии: {acc2.get_balance()}")  # 4000
except ValueError as e:
    print(f"Ошибка: {e}")
