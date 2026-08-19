# 03_loops.py
# টপিক: Loops (for / while / break / continue)
# ------------------------------------------------------
# C# vs Python:
#   C#     -> for (int i = 0; i < 5; i++) { ... }
#   Python -> for i in range(5): ...
#              Python এ ট্র্যাডিশনাল C-style for loop নেই; range() বা কোনো iterable
#              (list, string, dict ইত্যাদি) এর উপর দিয়ে লুপ চালানো হয়।
#   while loop প্রায় একই রকম, শুধু ব্রেস {} এর বদলে indentation ব্যবহার হয়।

# ---- range() দিয়ে for loop ----
print("range(5) দিয়ে গণনা:")
for i in range(5):              # 0,1,2,3,4 (5 বাদ, C# এর i<5 এর মতোই)
    print(i, end=" ")
print()

print("\nrange(1,6) দিয়ে ১ থেকে ৫:")
for i in range(1, 6):           # start=1, stop=6(exclusive)
    print(i, end=" ")
print()

print("\nrange(0,10,2) দিয়ে জোড় সংখ্যা:")
for i in range(0, 10, 2):       # start, stop, step
    print(i, end=" ")
print()

# ---- list এর উপর সরাসরি লুপ (C# এর foreach এর মতো) ----
fruits = ["আম", "কাঁঠাল", "লিচু"]
print("\n\nফলের তালিকা:")
for fruit in fruits:            # C#: foreach (var fruit in fruits)
    print("-", fruit)

# ---- enumerate() দিয়ে index + value একসাথে (C# এ manual index লাগে) ----
print("\nindex সহ ফলের তালিকা:")
for index, fruit in enumerate(fruits):
    print(f"{index}: {fruit}")

# ---- while loop ----
print("\nwhile loop দিয়ে countdown:")
count = 5
while count > 0:                # C# এর while(count > 0) এর মতোই
    print(count, end=" ")
    count -= 1                  # Python এ count-- নেই, count -= 1 ব্যবহার করতে হয়
print("Go!")

# ---- break ও continue ----
print("\nbreak উদাহরণ (5 পেলে থামবে):")
for i in range(10):
    if i == 5:
        break                    # লুপ সম্পূর্ণ বন্ধ করে দেয়
    print(i, end=" ")
print()

print("\ncontinue উদাহরণ (বিজোড় সংখ্যা স্কিপ করবে):")
for i in range(10):
    if i % 2 != 0:
        continue                 # শুধু এই iteration স্কিপ করে, পরের iteration এ যায়
    print(i, end=" ")
print()

# ---- বাস্তব উদাহরণ: শপিং কার্টের মোট দাম হিসাব ----
cart = {"Pen": 10, "Notebook": 50, "Bag": 500}   # আইটেম: দাম
total = 0
print("\n\nশপিং কার্ট:")
for item, price in cart.items():    # dict এর key-value একসাথে লুপ করা
    print(f"{item}: {price} টাকা")
    total += price

print(f"সর্বমোট: {total} টাকা")
