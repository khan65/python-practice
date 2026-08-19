# 02_exception_handling.py
# টপিক: Exception Handling (এরর হ্যান্ডলিং)
# ------------------------------------------------------
# C# vs Python:
#   C#     -> try { ... } catch (DivideByZeroException e) { ... } finally { ... }
#   Python -> try:      ...
#             except ZeroDivisionError as e: ...
#             finally:  ...
#   গঠন প্রায় হুবহু একই! মূল পার্থক্য:
#     - Python এ ব্লক বোঝাতে {} না, indentation ব্যবহার হয়
#     - Python এ exception class গুলোর নাম আলাদা (ZeroDivisionError, ValueError ইত্যাদি)
#     - Python এ 'raise' দিয়ে exception ছোঁড়া হয় (C#: 'throw')

# ---- বেসিক try/except ----
try:
    result = 10 / 0                       # ZeroDivisionError হবে
except ZeroDivisionError as e:            # C#: catch (DivideByZeroException e)
    print(f"এরর ধরা পড়লো: {e}")

# ---- একাধিক except ব্লক (ভিন্ন ভিন্ন এরর টাইপের জন্য) ----
def safe_divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        print("শূন্য দিয়ে ভাগ করা যায় না!")
        return None
    except TypeError:
        print("দুটোই সংখ্যা হতে হবে!")
        return None

print("\n--- safe_divide টেস্ট ---")
print(safe_divide(10, 2))
print(safe_divide(10, 0))
print(safe_divide(10, "abc"))

# ---- try/except/else/finally (Python এর 'else' -- C# এ এর সরাসরি সমতুল্য নেই) ----
def read_number(value):
    try:
        number = int(value)             # str -> int কনভার্শনে ValueError হতে পারে
    except ValueError:
        print(f"'{value}' কে সংখ্যায় রূপান্তর করা যায়নি।")
    else:
        # else ব্লক তখনই চলে যখন try তে কোনো এরর হয়নি
        print(f"'{value}' সফলভাবে {number} এ রূপান্তরিত হলো।")
    finally:
        # finally সবসময় চলে -- এরর হোক বা না হোক (C#: finally একই আচরণ)
        print("--- read_number কল শেষ ---\n")

read_number("123")
read_number("abc")

# ---- নিজের কাস্টম exception তৈরি করা (C#: custom exception class : Exception) ----
class InsufficientBalanceError(Exception):
    """ব্যালেন্স কম থাকলে এই কাস্টম exception ছোঁড়া হবে।"""
    pass

def withdraw(balance, amount):
    if amount > balance:
        raise InsufficientBalanceError(f"ব্যালেন্স {balance} টাকা, কিন্তু {amount} টাকা তুলতে চাচ্ছেন!")
    return balance - amount

print("--- কাস্টম exception ডেমো ---")
try:
    new_balance = withdraw(500, 1000)
except InsufficientBalanceError as e:
    print(f"এরর: {e}")
else:
    print(f"নতুন ব্যালেন্স: {new_balance}")

# ---- বাস্তব উদাহরণ: ইউজার ইনপুট থেকে বয়স নেওয়া (validation সহ) ----
def validate_age(age_str):
    try:
        age = int(age_str)
        if age < 0 or age > 120:
            raise ValueError("বয়স অবশ্যই ০ থেকে ১২০ এর মধ্যে হতে হবে।")
        return age
    except ValueError as e:
        print(f"ভুল ইনপুট: {e}")
        return None

print("\n--- বয়স validation ডেমো ---")
for test_input in ["25", "-5", "abc", "150"]:
    result = validate_age(test_input)
    print(f"ইনপুট '{test_input}' -> ফলাফল: {result}")
