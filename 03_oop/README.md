# 03_oop — Object-Oriented Programming in Python

## কভার করা টপিক
- `class` সংজ্ঞা ও `__init__` কনস্ট্রাক্টর
- Instance vs class ভ্যারিয়েবল
- `self` (C# এর `this` এর সমতুল্য, কিন্তু explicit)
- Access modifier কনভেনশন (`_protected`, `__private`)
- Inheritance (single ও multi-level): `BankAccount` → `SavingsAccount` → `FixedDepositAccount`
- `super()` দিয়ে প্যারেন্ট কনস্ট্রাক্টর/মেথড কল করা (C# এর `base` এর সমতুল্য)
- Method overriding (কোনো `virtual`/`override` কীওয়ার্ড ছাড়াই)
- `__str__` (C# এর `ToString()` override)
- `isinstance()` (C# এর `is` অপারেটর)

## পড়ার অর্ডার
1. `01_class_inheritance.py` — এই একটি ফাইলেই ৩টি ক্লাস (BankAccount, SavingsAccount, FixedDepositAccount) ও তাদের ইনহেরিটেন্স সম্পর্ক দেখানো আছে, ধাপে ধাপে কমেন্ট সহ।

রান করুন:
```bash
python 01_class_inheritance.py
```
