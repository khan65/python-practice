# 03_decorators.py
# টপিক: Decorators (একটি ফাংশনকে "wrap" করে তার আচরণ বাড়ানো/বদলানো)
# ------------------------------------------------------
# C# vs Python:
#   C#     -> Attributes ([Obsolete], [Authorize]) কিছুটা কাছাকাছি ধারণা, কিন্তু কাজ করার
#              পদ্ধতি ভিন্ন (attribute মেটাডেটা, decorator আসলে কোড wrap করে)।
#              AOP (Aspect-Oriented Programming) বা middleware এর সাথেও তুলনা করা যায়।
#   Python -> @decorator_name লিখে একটি ফাংশনের উপরে বসানো হয়, যা মূল ফাংশনকে
#              এক্সট্রা লজিক দিয়ে wrap করে দেয় -- মূল ফাংশনের কোড না বদলিয়েই।

# ============================================================
# ধাপ ১: বুঝি -- ফাংশন আসলে একটি "ভ্যালু" (Python এ ফাংশন first-class citizen)
# ============================================================
def say_hello():
    return "হ্যালো!"

my_func = say_hello           # ফাংশনকে ভ্যারিয়েবলে অ্যাসাইন করা যায় (কল না করেই)
print("ফাংশন ভ্যারিয়েবলে রাখা:", my_func())

# ============================================================
# ধাপ ২: একটি সাধারণ decorator ধাপে ধাপে তৈরি করা
# ============================================================
def simple_decorator(func):
    """এই ফাংশনটি আরেকটি ফাংশন (func) কে প্যারামিটার হিসেবে নেয়,
    এবং একটি নতুন 'wrapper' ফাংশন রিটার্ন করে যা func কে wrap করে।"""

    def wrapper():
        print("--- ফাংশন কল হওয়ার আগে ---")
        result = func()                # আসল ফাংশন কল হচ্ছে
        print("--- ফাংশন কল হওয়ার পরে ---")
        return result

    return wrapper                     # wrapper ফাংশনটাই রিটার্ন হচ্ছে (কল না করে)

def greet():
    print("সবাইকে শুভেচ্ছা!")

# ---- ম্যানুয়ালি decorator apply করা (@ সিনট্যাক্স ছাড়া, বোঝার জন্য) ----
decorated_greet = simple_decorator(greet)
print("\nম্যানুয়াল decorator:")
decorated_greet()

# ---- একই জিনিস @ সিনট্যাক্স দিয়ে (এটাই আসল/প্রচলিত পদ্ধতি) ----
@simple_decorator            # এই লাইনটা আসলে: greet2 = simple_decorator(greet2)
def greet2():
    print("@ সিনট্যাক্স দিয়ে শুভেচ্ছা!")

print("\n@ সিনট্যাক্স decorator:")
greet2()

# ============================================================
# ধাপ ৩: প্যারামিটার সহ ফাংশনের জন্য decorator (*args, **kwargs ব্যবহার করে)
# ============================================================
def log_execution(func):
    """ফাংশন কল হওয়ার সময় লগ প্রিন্ট করে -- বাস্তবে logging/debugging এ খুব কমন ব্যবহার।"""
    def wrapper(*args, **kwargs):      # যেকোনো সংখ্যক আর্গুমেন্ট নেওয়ার জন্য
        print(f"[LOG] '{func.__name__}' কল হচ্ছে, আর্গুমেন্ট: {args}")
        result = func(*args, **kwargs) # মূল ফাংশনে আর্গুমেন্ট পাস করে কল করা
        print(f"[LOG] '{func.__name__}' রিটার্ন করলো: {result}")
        return result
    return wrapper

@log_execution
def add(a, b):
    return a + b

print("\n--- log_execution decorator ---")
add(5, 7)

# ============================================================
# বাস্তব উদাহরণ: ফাংশনের রান-টাইম মাপার decorator
# ============================================================
import time

def measure_time(func):
    """ফাংশন চালাতে কত সময় লাগলো তা মাপে -- performance monitoring এ ব্যবহার হয়।"""
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print(f"'{func.__name__}' চলতে সময় লাগলো: {end - start:.6f} সেকেন্ড")
        return result
    return wrapper

@measure_time
def slow_sum(n):
    """১ থেকে n পর্যন্ত যোগফল বের করে (ইচ্ছাকৃতভাবে ধীর loop দিয়ে)।"""
    total = 0
    for i in range(1, n + 1):
        total += i
    return total

print("\n--- measure_time decorator ---")
result = slow_sum(1_000_000)
print("যোগফল:", result)
