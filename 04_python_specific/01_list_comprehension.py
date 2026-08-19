# 01_list_comprehension.py
# টপিক: List Comprehension (Python-specific, C# এ সরাসরি নেই)
# ------------------------------------------------------
# C# vs Python:
#   C#     -> var squares = numbers.Select(n => n * n).ToList();   (LINQ ব্যবহার করতে হয়)
#   Python -> squares = [n * n for n in numbers]                    (built-in সিনট্যাক্স)
#   List comprehension হলো এক লাইনে লুপ + কন্ডিশন দিয়ে নতুন লিস্ট তৈরি করার সহজ উপায়।

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# ---- ধাপ ১: সাধারণ for loop দিয়ে (পুরাতন পদ্ধতি) ----
squares_loop = []
for n in numbers:
    squares_loop.append(n * n)
print("loop দিয়ে বর্গ:", squares_loop)

# ---- ধাপ ২: একই কাজ list comprehension দিয়ে (নতুন/সংক্ষিপ্ত পদ্ধতি) ----
squares_comp = [n * n for n in numbers]        # [expression for item in iterable]
print("comprehension দিয়ে বর্গ:", squares_comp)

# ---- ধাপ ৩: কন্ডিশন সহ comprehension (filter করা) ----
even_numbers = [n for n in numbers if n % 2 == 0]     # [expr for item in iterable if condition]
print("\nজোড় সংখ্যা:", even_numbers)

# ---- ধাপ ৪: if-else সহ comprehension (transform + condition একসাথে) ----
labels = ["জোড়" if n % 2 == 0 else "বিজোড়" for n in numbers]
print("লেবেল:", labels)

# ---- ধাপ ৫: স্ট্রিং নিয়ে কাজ করা ----
words = ["python", "java", "csharp", "go"]
uppercase_words = [word.upper() for word in words]
print("\nবড় হাতের অক্ষর:", uppercase_words)

long_words = [word for word in words if len(word) > 4]
print("৪ অক্ষরের বেশি শব্দ:", long_words)

# ---- ধাপ ৬: dict comprehension (bonus, একই কনসেপ্ট dict এর জন্য) ----
word_lengths = {word: len(word) for word in words}
print("\nশব্দের দৈর্ঘ্য (dict comprehension):", word_lengths)

# ---- বাস্তব উদাহরণ: স্টুডেন্টদের মধ্যে যারা পাস করেছে তাদের নাম বের করা ----
students = [
    {"name": "রাহিম", "marks": 75},
    {"name": "করিম", "marks": 40},
    {"name": "সুমি", "marks": 90},
    {"name": "নিশাত", "marks": 30},
]

passed_students = [s["name"] for s in students if s["marks"] >= 50]   # filter + extract একসাথে
print("\nপাস করা ছাত্ররা:", passed_students)

# ---- বাস্তব উদাহরণ: প্রাইস লিস্টে ১০% ভ্যাট যোগ করা ----
prices = [100, 250, 500, 1000]
prices_with_vat = [round(price * 1.10, 2) for price in prices]
print("VAT সহ দাম:", prices_with_vat)
