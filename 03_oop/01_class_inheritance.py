# 01_class_inheritance.py
# টপিক: Class, __init__, Inheritance
# ------------------------------------------------------
# C# vs Python:
#   C#     -> public class Account { public Account(string owner) { Owner = owner; } }
#              কনস্ট্রাক্টরের নাম ক্লাসের নামের মতোই হয়।
#   Python -> class Account: def __init__(self, owner): self.owner = owner
#              কনস্ট্রাক্টরের নাম সবসময় __init__, এবং প্রথম প্যারামিটার সবসময় self
#              (C# এর 'this' এর মতো, কিন্তু Python এ এটা explicit ভাবে লিখতে হয়)।
#   Access modifiers: C# এ public/private/protected কীওয়ার্ড আছে।
#              Python এ সেগুলো নেই, বরং কনভেনশন ব্যবহার হয়:
#                _name  -> protected (কনভেনশন, ইচ্ছা করলে বাইরে থেকে অ্যাক্সেস করা যায়)
#                __name -> private-ish (name mangling হয়, বাইরে থেকে সহজে অ্যাক্সেস করা যায় না)

# ============================================================
# বেস ক্লাস: BankAccount
# ============================================================
class BankAccount:
    """একটি সাধারণ ব্যাংক অ্যাকাউন্টের বেস ক্লাস।"""

    bank_name = "Python National Bank"     # ক্লাস ভ্যারিয়েবল (সব instance শেয়ার করে, C#: static field)

    def __init__(self, owner, balance=0):   # __init__ = কনস্ট্রাক্টর
        self.owner = owner                  # instance ভ্যারিয়েবল (C#: instance field)
        self._balance = balance             # _balance -> protected কনভেনশন (subclass অ্যাক্সেস করতে পারে)

    def deposit(self, amount):
        """টাকা জমা দেওয়ার মেথড।"""
        if amount <= 0:
            print("জমার পরিমাণ অবশ্যই পজিটিভ হতে হবে!")
            return
        self._balance += amount
        print(f"{amount} টাকা জমা হলো। নতুন ব্যালেন্স: {self._balance}")

    def withdraw(self, amount):
        """টাকা তোলার মেথড।"""
        if amount > self._balance:
            print("পর্যাপ্ত ব্যালেন্স নেই!")
            return
        self._balance -= amount
        print(f"{amount} টাকা উত্তোলন হলো। নতুন ব্যালেন্স: {self._balance}")

    def get_balance(self):
        return self._balance

    def __str__(self):
        # __str__ -> C# এর ToString() override এর সমতুল্য
        return f"[{self.bank_name}] {self.owner} এর অ্যাকাউন্ট, ব্যালেন্স: {self._balance}"


# ============================================================
# চাইল্ড ক্লাস ১: SavingsAccount (BankAccount থেকে ইনহেরিট করছে)
# ============================================================
class SavingsAccount(BankAccount):
    """সঞ্চয়ী অ্যাকাউন্ট -- সুদ (interest) যোগ করার সুবিধা আছে।"""

    def __init__(self, owner, balance=0, interest_rate=0.05):
        super().__init__(owner, balance)    # C#: base(owner, balance) -> প্যারেন্ট কনস্ট্রাক্টর কল
        self.interest_rate = interest_rate  # নতুন attribute শুধু SavingsAccount এর

    def add_interest(self):
        """ব্যালেন্সের উপর সুদ যোগ করে।"""
        interest = self._balance * self.interest_rate
        self.deposit(interest)              # প্যারেন্ট ক্লাসের deposit() মেথড পুনঃব্যবহার (reuse)
        print(f"সুদ যোগ হলো: {interest:.2f} টাকা")


# ============================================================
# চাইল্ড ক্লাস ২: FixedDepositAccount (SavingsAccount থেকে ইনহেরিট -- multi-level inheritance)
# ============================================================
class FixedDepositAccount(SavingsAccount):
    """ফিক্সড ডিপোজিট -- মেয়াদ শেষ না হলে টাকা তোলা যায় না (withdraw override করা হয়েছে)।"""

    def __init__(self, owner, balance, interest_rate, maturity_years):
        super().__init__(owner, balance, interest_rate)   # চেইন করে উপরের প্যারেন্টের init কল হচ্ছে
        self.maturity_years = maturity_years
        self.is_matured = False

    def withdraw(self, amount):
        # method overriding: প্যারেন্টের withdraw() এর আচরণ পরিবর্তন করা হচ্ছে
        # C# এ এর জন্য 'virtual'/'override' কীওয়ার্ড লাগে; Python এ শুধু একই নামে
        # মেথড লিখলেই override হয়ে যায় (কোনো বিশেষ কীওয়ার্ড লাগে না)।
        if not self.is_matured:
            print(f"এই অ্যাকাউন্ট থেকে {self.maturity_years} বছর মেয়াদ শেষ না হলে টাকা তোলা যাবে না!")
            return
        super().withdraw(amount)            # মেয়াদ শেষ হলে প্যারেন্টের আসল withdraw() ব্যবহার

    def mature(self):
        self.is_matured = True
        print(f"{self.owner} এর ফিক্সড ডিপোজিট মেয়াদপূর্তি হয়েছে। এখন টাকা তোলা যাবে।")


# ============================================================
# ডেমো / আউটপুট
# ============================================================
print("--- সাধারণ BankAccount ---")
acc1 = BankAccount("রাহিম", 1000)
print(acc1)                        # __str__ কল হচ্ছে
acc1.deposit(500)
acc1.withdraw(2000)                # অপর্যাপ্ত ব্যালেন্স
acc1.withdraw(300)

print("\n--- SavingsAccount (inheritance ডেমো) ---")
acc2 = SavingsAccount("করিম", 2000, interest_rate=0.1)
print(acc2)
acc2.add_interest()                # SavingsAccount এর নিজস্ব মেথড
acc2.deposit(100)                  # BankAccount থেকে ইনহেরিট করা মেথড ব্যবহার হচ্ছে

print("\n--- FixedDepositAccount (multi-level inheritance + method override ডেমো) ---")
acc3 = FixedDepositAccount("সুমি", 5000, interest_rate=0.08, maturity_years=3)
print(acc3)
acc3.withdraw(1000)                 # মেয়াদ শেষ হয়নি, তাই ব্লক হবে
acc3.mature()                       # মেয়াদ পূর্ণ করা হলো
acc3.withdraw(1000)                 # এখন কাজ করবে

# isinstance() দিয়ে চেক করা -- C#: obj is SomeType
print(f"\nacc3 কি BankAccount এর instance? {isinstance(acc3, BankAccount)}")   # True (inheritance chain)
print(f"acc3 কি SavingsAccount এর instance? {isinstance(acc3, SavingsAccount)}")  # True
print(f"acc1 কি SavingsAccount এর instance? {isinstance(acc1, SavingsAccount)}")  # False
