# main.py
# টপিক: Modules ও Packages ব্যবহার (import)
# ------------------------------------------------------
# C# vs Python:
#   C#     -> using MyApp.MyPackage;   (namespace ইমপোর্ট)
#   Python -> import mypkg              বা   from mypkg import add
#              Python এ পুরো মডিউল ইমপোর্ট করা যায়, অথবা নির্দিষ্ট ফাংশন/ক্লাস বেছে
#              ইমপোর্ট করা যায় (C# এ using directive পুরো namespace আনে, নির্দিষ্ট
#              মেথড বেছে আনার সুবিধা নেই)।

import math                      # ---- বিল্ট-ইন module ইমপোর্ট (Python এর সাথেই আসে) ----
import random

# ---- বিল্ট-ইন মডিউলের ফাংশন ব্যবহার ----
print("--- বিল্ট-ইন মডিউল (math, random) ---")
print("math.sqrt(16) =", math.sqrt(16))          # C#: Math.Sqrt(16)
print("math.pi =", math.pi)                       # C#: Math.PI
print("random.randint(1, 10) =", random.randint(1, 10))   # ১ থেকে ১০ এর মধ্যে র‍্যান্ডম সংখ্যা

# ---- নিজের তৈরি প্যাকেজ ইমপোর্ট করা (mypkg -- একই ফোল্ডারে থাকা প্যাকেজ) ----
print("\n--- নিজের প্যাকেজ (mypkg) ---")
import mypkg                              # পুরো প্যাকেজ ইমপোর্ট (__init__.py চলবে)

print("add(5, 3) =", mypkg.add(5, 3))              # __init__.py তে re-export করা ফাংশন
print("multiply(4, 6) =", mypkg.multiply(4, 6))

greeter = mypkg.Greeter("রাহিম")                   # প্যাকেজ থেকে ক্লাস ব্যবহার
print(greeter.greet())

# ---- নির্দিষ্ট জিনিস বেছে ইমপোর্ট করা (আরেকভাবে) ----
from mypkg.helper import add as add_numbers        # 'as' দিয়ে alias/ছদ্মনাম দেওয়া যায়
print("\nfrom...import as ব্যবহার করে add_numbers(10, 20) =", add_numbers(10, 20))

# ---- বাস্তব উদাহরণ: math মডিউল দিয়ে বৃত্তের ক্ষেত্রফল হিসাব ----
def circle_area(radius):
    """math.pi ব্যবহার করে বৃত্তের ক্ষেত্রফল বের করে।"""
    return math.pi * radius ** 2

print(f"\nব্যাসার্ধ ৫ এর বৃত্তের ক্ষেত্রফল: {circle_area(5):.2f}")

# ---- বাস্তব উদাহরণ: random মডিউল দিয়ে লটারি নাম্বার জেনারেট করা ----
lottery_numbers = random.sample(range(1, 50), 6)    # ১-৪৯ থেকে ৬টি ইউনিক সংখ্যা
print("লটারি নাম্বার:", sorted(lottery_numbers))

# ---------------------------------------------------------------
# এই ফাইলটি রান করতে টার্মিনাল থেকে এই ফোল্ডারে গিয়ে চালাতে হবে:
#   cd 05_file_and_exception/03_modules_and_packages
#   python main.py
# (mypkg একটি লোকাল প্যাকেজ বলে, main.py যে ফোল্ডারে আছে সেখান থেকেই রান করতে হবে)
# ---------------------------------------------------------------
