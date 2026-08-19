# 01_variables.py
# টপিক: Variables ও Data Types
# ------------------------------------------------------
# C# vs Python:
#   C#     -> int age = 25;      (টাইপ আগে থেকে ঘোষণা করতে হয়, statically typed)
#   Python -> age = 25            (টাইপ ঘোষণার দরকার নেই, dynamically typed)
#   Python এ ভ্যারিয়েবলের টাইপ রানটাইমে ঠিক হয়, এবং একই ভ্যারিয়েবলে পরে অন্য টাইপের
#   মান বসানো যায় (C# এ সেটা কম্পাইল এরর দিবে যদি var/int ফিক্সড থাকে)।

# ---- বেসিক ডেটা টাইপ ----
name = "Anamul"          # str -> স্ট্রিং (C# এর string এর মতো)
age = 28                 # int -> পূর্ণসংখ্যা (C# এর int)
height = 5.9             # float -> দশমিক সংখ্যা (C# এর double/float)
is_learning = True       # bool -> True/False (C# এ True/False lowercase হতো: true/false)
salary = None            # None -> C# এর null এর সমতুল্য

# ---- টাইপ চেক করা ----
print("name:", name, "-> type:", type(name))         # type() দিয়ে ডেটা টাইপ জানা যায়
print("age:", age, "-> type:", type(age))
print("height:", height, "-> type:", type(height))
print("is_learning:", is_learning, "-> type:", type(is_learning))
print("salary:", salary, "-> type:", type(salary))

# ---- একাধিক ভ্যারিয়েবল একসাথে অ্যাসাইন করা (Python-specific, C# এ সরাসরি নেই) ----
x, y, z = 1, 2, 3
print("\nমাল্টিপল অ্যাসাইনমেন্ট:", x, y, z)

# ---- টাইপ কনভার্শন (C# এর Convert.ToInt32() এর মতো, কিন্তু সিনট্যাক্স সহজ) ----
age_str = "30"
age_int = int(age_str)          # str -> int
print("\nস্ট্রিং থেকে int:", age_int, type(age_int))

price_int = 100
price_str = str(price_int)      # int -> str
print("int থেকে স্ট্রিং:", price_str, type(price_str))

# ---- f-string দিয়ে ফরম্যাটিং (C# এর $"{variable}" এর মতোই কাজ করে) ----
print(f"\n{name} এর বয়স {age} বছর এবং উচ্চতা {height} ফুট।")

# ---- বাস্তব উদাহরণ: একটি প্রোডাক্টের দাম ও ডিসকাউন্ট হিসাব ----
product_name = "Laptop"
price = 55000          # টাকা
discount_percent = 10  # শতাংশ

discount_amount = price * discount_percent / 100      # ডিসকাউন্টের পরিমাণ
final_price = price - discount_amount                  # চূড়ান্ত দাম

print(f"\nপ্রোডাক্ট: {product_name}")
print(f"আসল দাম: {price} টাকা")
print(f"ডিসকাউন্ট: {discount_percent}% = {discount_amount} টাকা")
print(f"চূড়ান্ত দাম: {final_price} টাকা")
