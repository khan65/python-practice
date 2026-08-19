# 04_functions.py
# টপিক: Functions
# ------------------------------------------------------
# C# vs Python:
#   C#     -> public int Add(int a, int b) { return a + b; }
#              রিটার্ন টাইপ ও প্যারামিটার টাইপ বাধ্যতামূলক ঘোষণা করতে হয়।
#   Python -> def add(a, b): return a + b
#              def কীওয়ার্ড দিয়ে ফাংশন লেখা হয়, টাইপ ঘোষণা ঐচ্ছিক (type hints দেওয়া যায়
#              কিন্তু enforced হয় না রানটাইমে)।

# ---- বেসিক ফাংশন ----
def greet(name):                     # সাধারণ ফাংশন সংজ্ঞা
    """একজনকে শুভেচ্ছা জানায়।"""     # docstring -> C# এর /// XML comment এর মতো ডকুমেন্টেশন
    return f"হ্যালো, {name}!"

print(greet("রাহিম"))

# ---- ডিফল্ট প্যারামিটার (C# এও আছে, syntax প্রায় একই) ----
def greet_with_time(name, time="সকাল"):
    return f"শুভ {time}, {name}!"

print(greet_with_time("করিম"))                  # ডিফল্ট ভ্যালু ব্যবহার হবে
print(greet_with_time("করিম", "সন্ধ্যা"))        # ওভাররাইড করা ভ্যালু

# ---- টাইপ হিন্ট সহ ফাংশন (Python এ ঐচ্ছিক, শুধু readability এর জন্য) ----
def add(a: int, b: int) -> int:
    return a + b

print("\nযোগফল:", add(5, 7))

# ---- একাধিক মান রিটার্ন (Python এ tuple হিসেবে সহজেই রিটার্ন করা যায়) ----
# C# এ এর জন্য out parameter বা Tuple<> ব্যবহার করতে হয়, Python এ সরাসরি করা যায়।
def get_min_max(numbers):
    return min(numbers), max(numbers)           # একাধিক ভ্যালু কমা দিয়ে রিটার্ন

low, high = get_min_max([4, 2, 9, 1, 7])         # unpacking করে দুই ভ্যারিয়েবলে নেওয়া
print(f"\nসর্বনিম্ন: {low}, সর্বোচ্চ: {high}")

# ---- *args ও **kwargs (variable-length arguments, C# এর params[] এর সাথে তুলনীয়) ----
def total_marks(*marks):                        # *args -> যেকোনো সংখ্যক পজিশনাল আর্গুমেন্ট
    return sum(marks)

print("\nমোট মার্কস:", total_marks(80, 90, 75, 60))

def print_profile(**details):                   # **kwargs -> যেকোনো সংখ্যক কীওয়ার্ড আর্গুমেন্ট
    for key, value in details.items():
        print(f"{key}: {value}")

print("\nপ্রোফাইল:")
print_profile(name="Anamul", age=28, city="Dhaka")

# ---- বাস্তব উদাহরণ: সহজ ক্যালকুলেটর ফাংশন ----
def calculate(a, b, operation="add"):
    """operation অনুযায়ী দুইটি সংখ্যার হিসাব করে।"""
    if operation == "add":
        return a + b
    elif operation == "subtract":
        return a - b
    elif operation == "multiply":
        return a * b
    elif operation == "divide":
        if b == 0:
            return "শূন্য দিয়ে ভাগ করা যায় না!"
        return a / b
    else:
        return "অজানা অপারেশন"

print(f"\n10 + 5 = {calculate(10, 5, 'add')}")
print(f"10 - 5 = {calculate(10, 5, 'subtract')}")
print(f"10 * 5 = {calculate(10, 5, 'multiply')}")
print(f"10 / 0 = {calculate(10, 0, 'divide')}")
