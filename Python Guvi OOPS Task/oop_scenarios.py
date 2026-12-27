class BankAccount:
    def __init__(self, account_number, balance=0.0):
        if balance < 0:
            raise ValueError("Starting balance cannot be negative.")
        self.__account_number = str(account_number)
        self.__balance = float(balance)

    @property
    def account_number(self):
        return self.__account_number

    @property
    def balance(self):
        return self.__balance

    @property
    def minimum_balance(self):
        return 0.0

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit amount must be greater than zero.")
        self.__balance += float(amount)
        return self.__balance

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be greater than zero.")
        if self.__balance - amount < self.minimum_balance:
            raise ValueError("Withdrawal would violate the account balance limit.")
        self.__balance -= float(amount)
        return self.__balance


class SavingsAccount(BankAccount):
    def __init__(self, account_number, balance=0.0, interest_rate=2.5):
        super().__init__(account_number, balance)
        if interest_rate < 0:
            raise ValueError("Interest rate cannot be negative.")
        self.interest_rate = float(interest_rate)

    def calculate_interest(self):
        return self.balance * self.interest_rate / 100


class CurrentAccount(BankAccount):
    def __init__(self, account_number, balance=0.0, minimum_balance=500.0):
        super().__init__(account_number, balance)
        if minimum_balance < 0:
            raise ValueError("Minimum balance cannot be negative.")
        self._minimum_balance = float(minimum_balance)

    @property
    def minimum_balance(self):
        return self._minimum_balance


class Employee:
    def __init__(self, name, salary):
        if salary < 0:
            raise ValueError("Salary cannot be negative.")
        self.name = name
        self.salary = float(salary)

    def calculate_salary(self):
        return self.salary


class RegularEmployee(Employee):
    def __init__(self, name, salary, bonus=0.0):
        super().__init__(name, salary)
        self.bonus = float(bonus)

    def calculate_salary(self):
        return self.salary + self.bonus


class ContractEmployee(Employee):
    def __init__(self, name, hourly_rate, hours_worked):
        super().__init__(name, hourly_rate)
        self.hours_worked = float(hours_worked)

    def calculate_salary(self):
        return self.salary * self.hours_worked


class Manager(Employee):
    def __init__(self, name, salary, management_bonus):
        super().__init__(name, salary)
        self.management_bonus = float(management_bonus)

    def calculate_salary(self):
        return self.salary + self.management_bonus


class Vehicle:
    def __init__(self, model, rental_rate):
        if rental_rate < 0:
            raise ValueError("Rental rate cannot be negative.")
        self.model = model
        self.rental_rate = float(rental_rate)

    def calculate_rental(self, days):
        if days <= 0:
            raise ValueError("Rental duration must be at least one day.")
        return self.rental_rate * days


class Car(Vehicle):
    def __init__(self, model, rental_rate, insurance_per_day):
        super().__init__(model, rental_rate)
        self.insurance_per_day = float(insurance_per_day)

    def calculate_rental(self, days):
        return super().calculate_rental(days) + self.insurance_per_day * days


class Bike(Vehicle):
    def __init__(self, model, rental_rate, helmet_fee):
        super().__init__(model, rental_rate)
        self.helmet_fee = float(helmet_fee)

    def calculate_rental(self, days):
        return super().calculate_rental(days) + self.helmet_fee


class Truck(Vehicle):
    def __init__(self, model, rental_rate, load_fee_per_day):
        super().__init__(model, rental_rate)
        self.load_fee_per_day = float(load_fee_per_day)

    def calculate_rental(self, days):
        return super().calculate_rental(days) + self.load_fee_per_day * days


if __name__ == "__main__":
    savings = SavingsAccount("SA-1001", 1000, 3.0)
    savings.deposit(250)
    savings.withdraw(100)
    print("Savings balance:", savings.balance)
    print("Savings interest:", savings.calculate_interest())

    current = CurrentAccount("CA-2001", 2000, 500)
    current.withdraw(300)
    print("Current account balance:", current.balance)

    employees = [
        RegularEmployee("Asha", 40000, 5000),
        ContractEmployee("Ravi", 500, 80),
        Manager("Mina", 60000, 10000),
    ]
    for employee in employees:
        print(f"{employee.name} salary: {employee.calculate_salary():.2f}")

    vehicles = [
        Car("City Car", 2500, 300),
        Bike("City Bike", 700, 100),
        Truck("Cargo Truck", 5000, 800),
    ]
    for vehicle in vehicles:
        print(f"{vehicle.model} for 3 days: {vehicle.calculate_rental(3):.2f}")
