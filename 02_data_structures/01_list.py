# 01_list.py
# টপিক: List (Python এর সবচেয়ে বেশি ব্যবহৃত ডেটা স্ট্রাকচার)
# ------------------------------------------------------
# C# vs Python:
#   C#     -> List<int> numbers = new List<int>();  (টাইপ ফিক্সড, generic)
#   Python -> numbers = []                            (যেকোনো টাইপের মিশ্রণ রাখা যায়)
#   Python এর list = C# এর List<T> এর মতো: dynamic (resizable) array।

# ---- লিস্ট তৈরি ও অ্যাক্সেস ----
fruits = ["আম", "কাঁঠাল", "লিচু", "কলা"]
print("পুরো লিস্ট:", fruits)
print("প্রথম আইটেম (index 0):", fruits[0])
print("শেষ আইটেম (index -1):", fruits[-1])          # negative index -> C# এ নেই!
print("প্রথম দুটি (slicing):", fruits[0:2])           # slicing -> Python-specific সুবিধা

# ---- আইটেম যোগ/বিয়োগ ----
fruits.append("আনারস")            # C#: list.Add()
print("\nappend এর পর:", fruits)

fruits.remove("কলা")              # C#: list.Remove()
print("remove এর পর:", fruits)

fruits.insert(1, "পেয়ারা")        # নির্দিষ্ট ইনডেক্সে ঢোকানো, C#: list.Insert()
print("insert এর পর:", fruits)

popped = fruits.pop()             # শেষের আইটেম সরিয়ে রিটার্ন করে
print(f"pop করা হলো: {popped}, এখন লিস্ট:", fruits)

# ---- লিস্ট সর্ট ও রিভার্স ----
numbers = [5, 2, 9, 1, 7]
numbers.sort()                    # in-place sort, C#: list.Sort()
print("\nsort এর পর:", numbers)

numbers.sort(reverse=True)        # বড় থেকে ছোট
print("reverse sort:", numbers)

# ---- length ও membership check ----
print("\nলিস্টের দৈর্ঘ্য:", len(numbers))     # C#: list.Count
print("৯ আছে কিনা:", 9 in numbers)             # C#: list.Contains(9)

# ---- লুপ দিয়ে প্রসেস করা ----
print("\nপ্রতিটি সংখ্যাকে দ্বিগুণ করে দেখানো:")
for n in numbers:
    print(n, "->", n * 2)

# ---- বাস্তব উদাহরণ: To-Do লিস্ট ম্যানেজমেন্ট ----
todo_list = []

def add_task(task):
    todo_list.append(task)
    print(f"টাস্ক যোগ হলো: {task}")

def complete_task(task):
    if task in todo_list:
        todo_list.remove(task)
        print(f"টাস্ক শেষ হলো: {task}")
    else:
        print(f"টাস্ক পাওয়া যায়নি: {task}")

print("\n--- টু-ডু লিস্ট ডেমো ---")
add_task("বাজার করা")
add_task("রিপোর্ট লেখা")
add_task("মিটিং এ যাওয়া")
print("বর্তমান টাস্কসমূহ:", todo_list)

complete_task("রিপোর্ট লেখা")
print("বাকি টাস্কসমূহ:", todo_list)
