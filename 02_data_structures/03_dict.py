# 03_dict.py
# টপিক: Dictionary (key-value pair সংরক্ষণ)
# ------------------------------------------------------
# C# vs Python:
#   C#     -> Dictionary<string, int> ages = new Dictionary<string, int>();
#              টাইপ ফিক্সড করে ঘোষণা করতে হয়।
#   Python -> ages = {}
#              টাইপ ফিক্সড না, key/value যেকোনো টাইপের হতে পারে (key hashable হতে হবে)।

# ---- ডিকশনারি তৈরি ও অ্যাক্সেস ----
student = {
    "name": "রাহিম",
    "age": 22,
    "department": "CSE",
}
print("ছাত্রের তথ্য:", student)
print("নাম:", student["name"])                    # C#: dict["name"]
print("বয়স (.get দিয়ে নিরাপদভাবে):", student.get("age"))
print("অনুপস্থিত key (.get, ডিফল্ট সহ):", student.get("cgpa", "N/A"))  # C#: TryGetValue

# ---- নতুন key যোগ / আপডেট করা ----
student["cgpa"] = 3.85               # নতুন key-value যোগ
student["age"] = 23                  # বিদ্যমান key আপডেট
print("\nআপডেট করার পর:", student)

# ---- key মুছে ফেলা ----
del student["cgpa"]                  # C#: dict.Remove("cgpa")
print("cgpa মোছার পর:", student)

# ---- key/value/items নিয়ে লুপ চালানো ----
print("\nসব key:", list(student.keys()))
print("সব value:", list(student.values()))

print("\nসব key-value জোড়া:")
for key, value in student.items():
    print(f"{key}: {value}")

# ---- key আছে কিনা চেক করা (C#: dict.ContainsKey()) ----
if "name" in student:
    print("\n'name' key টি আছে।")

# ---- বাস্তব উদাহরণ: প্রোডাক্ট ইনভেন্টরি (dict of dict) ----
inventory = {
    "P001": {"name": "কলম", "price": 10, "stock": 100},
    "P002": {"name": "নোটবুক", "price": 50, "stock": 40},
    "P003": {"name": "ব্যাগ", "price": 500, "stock": 15},
}

print("\n--- প্রোডাক্ট ইনভেন্টরি ---")
for code, details in inventory.items():
    print(f"{code}: {details['name']} - দাম: {details['price']}, স্টক: {details['stock']}")

# বাস্তব উদাহরণ: বিক্রয়ের পর স্টক আপডেট করা
def sell_product(code, quantity):
    if code in inventory and inventory[code]["stock"] >= quantity:
        inventory[code]["stock"] -= quantity
        print(f"\n{quantity} টি '{inventory[code]['name']}' বিক্রি হলো।")
    else:
        print(f"\nপর্যাপ্ত স্টক নেই বা প্রোডাক্ট পাওয়া যায়নি: {code}")

sell_product("P002", 5)
print("বিক্রির পর স্টক:", inventory["P002"]["stock"])

# ---- word frequency count (dict এর ক্লাসিক ব্যবহার) ----
text = "python is easy python is fun python is powerful"
word_count = {}
for word in text.split():                 # স্পেস দিয়ে ভাগ করে প্রতিটি শব্দ
    word_count[word] = word_count.get(word, 0) + 1   # আগে থাকলে +1, না থাকলে 1

print("\nশব্দ গণনা:", word_count)
