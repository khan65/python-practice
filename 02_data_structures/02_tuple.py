# 02_tuple.py
# টপিক: Tuple (অপরিবর্তনীয়/immutable লিস্ট)
# ------------------------------------------------------
# C# vs Python:
#   C#     -> var point = (3, 4);            (C# 7+ এ ValueTuple আছে, প্রায় একই ধারণা)
#   Python -> point = (3, 4)
#   মূল পার্থক্য: Python tuple একবার তৈরি হলে এর ভেতরের মান বদলানো যায় না (immutable),
#   যেখানে list এর মান বদলানো যায় (mutable)। এই কারণেই tuple ব্যবহার হয় এমন ডেটার জন্য
#   যা পরে পরিবর্তন হওয়ার কথা না (যেমন coordinates, fixed config)।

# ---- টাপল তৈরি ও অ্যাক্সেস ----
point = (3, 4)                       # প্যারেন্থেসিস () দিয়ে টাপল তৈরি হয়
print("পয়েন্ট:", point)
print("x =", point[0], ", y =", point[1])

# ---- টাপল unpacking (খুবই কমন Python idiom) ----
x, y = point                         # সরাসরি ভ্যারিয়েবলে ভেঙে নেওয়া
print(f"\nUnpacked: x={x}, y={y}")

# ---- ইমিউটেবিলিটি ডেমো ----
try:
    point[0] = 10                    # এটা এরর দেবে, কারণ tuple immutable
except TypeError as e:
    print(f"\nএরর হলো (যেমনটা প্রত্যাশিত): {e}")
    print("লিস্ট হলে এটা কাজ করত, কিন্তু tuple মডিফাই করা যায় না।")

# ---- একাধিক আইটেম সহ টাপল ও লুপ ----
student = ("রাহিম", 22, "CSE")       # নাম, বয়স, বিভাগ একসাথে
name, age, department = student      # unpacking
print(f"\nছাত্র: {name}, বয়স: {age}, বিভাগ: {department}")

# ---- টাপলের লিস্ট (বাস্তব উদাহরণ: একাধিক শহরের তাপমাত্রা) ----
city_temperatures = [
    ("ঢাকা", 32),
    ("চট্টগ্রাম", 30),
    ("সিলেট", 28),
]

print("\nশহরভিত্তিক তাপমাত্রা:")
for city, temp in city_temperatures:      # প্রতিটি টাপল সরাসরি unpack হচ্ছে লুপে
    print(f"{city}: {temp}°C")

# ---- ফাংশন থেকে একাধিক মান রিটার্ন (আগেও দেখেছি, tuple দিয়েই হয়) ----
def get_coordinates():
    return (23.8103, 90.4125)         # ঢাকার lat/long, tuple হিসেবে রিটার্ন

lat, lon = get_coordinates()
print(f"\nঢাকার অবস্থান: lat={lat}, lon={lon}")

# ---- কেন tuple ব্যবহার করব? ----
print("\nকেন tuple: dictionary এর key হিসেবে tuple ব্যবহার করা যায়, list যায় না!")
locations = {
    (23.8103, 90.4125): "ঢাকা",
    (22.3569, 91.7832): "চট্টগ্রাম",
}
print(locations[(23.8103, 90.4125)])
