# 02_lambda.py
# টপিক: Lambda Function (ছোট, নাম-ছাড়া ফাংশন)
# ------------------------------------------------------
# C# vs Python:
#   C#     -> Func<int, int, int> add = (a, b) => a + b;
#   Python -> add = lambda a, b: a + b
#   দুটোই একই ধারণা: এক লাইনের অ্যানোনিমাস (নাম-ছাড়া) ফাংশন।
#   Python এ lambda শুধু একটি expression রাখতে পারে (multi-statement লেখা যায় না)।

# ---- ধাপ ১: সাধারণ def ফাংশন দিয়ে ----
def add_normal(a, b):
    return a + b

print("সাধারণ ফাংশন:", add_normal(3, 5))

# ---- ধাপ ২: একই জিনিস lambda দিয়ে ----
add_lambda = lambda a, b: a + b        # lambda প্যারামিটার: এক্সপ্রেশন (return কীওয়ার্ড লাগে না)
print("lambda ফাংশন:", add_lambda(3, 5))

# ---- ধাপ ৩: lambda সাধারণত সরাসরি নাম ছাড়াই অন্য ফাংশনের ভেতরে ব্যবহার হয় ----
# যেমন sorted(), map(), filter() এর সাথে

# --- sorted() এর সাথে lambda: কাস্টম সর্টিং key ---
students = [("রাহিম", 75), ("করিম", 90), ("সুমি", 60)]

# নাম দিয়ে সর্ট (ডিফল্ট আচরণ)
sorted_by_name = sorted(students)
print("\nনাম দিয়ে সর্ট:", sorted_by_name)

# মার্কস দিয়ে সর্ট (lambda দিয়ে কোন ফিল্ড দিয়ে সর্ট হবে বলে দেওয়া হচ্ছে)
sorted_by_marks = sorted(students, key=lambda student: student[1])
print("মার্কস দিয়ে সর্ট:", sorted_by_marks)

# উল্টো ক্রমে (সবচেয়ে বেশি মার্কস আগে)
sorted_desc = sorted(students, key=lambda student: student[1], reverse=True)
print("মার্কস দিয়ে বড়-থেকে-ছোট সর্ট:", sorted_desc)

# ---- ধাপ ৪: map() এর সাথে lambda -- প্রতিটি আইটেমে ফাংশন প্রয়োগ করা ----
numbers = [1, 2, 3, 4, 5]
doubled = list(map(lambda n: n * 2, numbers))     # C#: numbers.Select(n => n * 2)
print("\nমাপ দিয়ে দ্বিগুণ:", doubled)

# ---- ধাপ ৫: filter() এর সাথে lambda -- কন্ডিশন অনুযায়ী ফিল্টার করা ----
even_numbers = list(filter(lambda n: n % 2 == 0, numbers))   # C#: numbers.Where(n => n % 2 == 0)
print("filter দিয়ে জোড় সংখ্যা:", even_numbers)

# ---- বাস্তব উদাহরণ: প্রোডাক্ট লিস্ট দাম অনুযায়ী সর্ট করা ----
products = [
    {"name": "মোবাইল", "price": 15000},
    {"name": "হেডফোন", "price": 800},
    {"name": "ল্যাপটপ", "price": 55000},
]

cheapest_first = sorted(products, key=lambda p: p["price"])
print("\nদাম অনুযায়ী সাজানো প্রোডাক্ট (কম থেকে বেশি):")
for p in cheapest_first:
    print(f"{p['name']}: {p['price']} টাকা")
