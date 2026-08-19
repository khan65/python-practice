# 02_conditionals.py
# টপিক: Conditionals (if / elif / else)
# ------------------------------------------------------
# C# vs Python:
#   C#     -> if (age >= 18) { ... } else if (...) { ... } else { ... }
#              কার্লি ব্রেস {} দিয়ে ব্লক বোঝানো হয়, প্রতি লাইনের শেষে সেমিকোলন (;)
#   Python -> if age >= 18:  ... elif ...: ... else: ...
#              ব্রেস/সেমিকোলন নেই — indentation (স্পেস/ট্যাব) দিয়েই ব্লক বোঝানো হয়!
#              ভুল ইনডেন্টেশন মানেই IndentationError, তাই খুব সাবধানে ইনডেন্ট বজায় রাখতে হয়।

# ---- বেসিক if / elif / else ----
age = 20

if age < 13:                     # কন্ডিশনের পর কোলন (:) বাধ্যতামূলক
    print("শিশু")
elif age < 20:                   # C# এর "else if" -> Python এ "elif"
    print("কিশোর")
else:
    print("প্রাপ্তবয়স্ক")

# ---- লজিক্যাল অপারেটর: and / or / not (C# এ &&, ||, !) ----
has_license = True
has_helmet = False

if has_license and has_helmet:
    print("বাইক চালানো নিরাপদ")
elif has_license and not has_helmet:
    print("লাইসেন্স আছে কিন্তু হেলমেট পরুন!")
else:
    print("বাইক চালানোর অনুমতি নেই")

# ---- Ternary expression (C# এর condition ? a : b এর মতো, কিন্তু ভিন্ন সিনট্যাক্স) ----
number = 7
result = "জোড়" if number % 2 == 0 else "বিজোড়"   # C#: number % 2 == 0 ? "জোড়" : "বিজোড়"
print(f"\n{number} সংখ্যাটি {result}")

# ---- বাস্তব উদাহরণ: গ্রেড ক্যালকুলেটর ----
def get_grade(marks: int) -> str:
    """মার্কস অনুযায়ী গ্রেড রিটার্ন করে।"""
    if marks >= 80:
        return "A+"
    elif marks >= 70:
        return "A"
    elif marks >= 60:
        return "B"
    elif marks >= 50:
        return "C"
    else:
        return "Fail"

for marks in [95, 72, 55, 40]:                 # বিভিন্ন মার্কস দিয়ে টেস্ট করা
    print(f"মার্কস: {marks} -> গ্রেড: {get_grade(marks)}")

# ---- বাস্তব উদাহরণ: লগইন সিস্টেম চেক (nested if) ----
username = "admin"
password = "1234"

if username == "admin":
    if password == "1234":
        print("\nলগইন সফল!")
    else:
        print("\nপাসওয়ার্ড ভুল!")
else:
    print("\nইউজারনেম পাওয়া যায়নি!")
