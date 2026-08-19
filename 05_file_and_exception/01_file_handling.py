# 01_file_handling.py
# টপিক: File Handling (ফাইল পড়া/লেখা)
# ------------------------------------------------------
# C# vs Python:
#   C#     -> using (StreamWriter sw = new StreamWriter("file.txt")) { sw.WriteLine("..."); }
#              'using' ব্লক দিয়ে resource automatically dispose হয়।
#   Python -> with open("file.txt", "w") as f: f.write("...")
#              'with' ব্লক ঠিক একই কাজ করে -- ব্লক শেষ হলে ফাইল automatically বন্ধ হয়ে যায়
#              (এটাকে বলে "context manager", C# এর using এর সমতুল্য)।

import os

# এই স্ক্রিপ্টের ফোল্ডারেই ফাইল তৈরি হবে, যাতে যেখান থেকেই রান করি সমস্যা না হয়
folder = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(folder, "notes.txt")

# ---- ফাইলে লেখা (write mode "w" -- আগের কন্টেন্ট থাকলে মুছে নতুন করে লেখে) ----
with open(file_path, "w", encoding="utf-8") as f:   # "w" = write mode
    f.write("প্রথম লাইন: Python শেখা শুরু।\n")
    f.write("দ্বিতীয় লাইন: File handling শিখছি।\n")
print(f"ফাইল লেখা হলো: {file_path}")

# ---- ফাইলে যোগ করা (append mode "a" -- শেষে নতুন লাইন যোগ হয়, পুরনো ডেটা থাকে) ----
with open(file_path, "a", encoding="utf-8") as f:   # "a" = append mode
    f.write("তৃতীয় লাইন: এটা append mode দিয়ে যোগ হলো।\n")
print("append করা হলো।")

# ---- পুরো ফাইল একসাথে পড়া ----
with open(file_path, "r", encoding="utf-8") as f:   # "r" = read mode (ডিফল্ট)
    content = f.read()
print("\n--- পুরো ফাইলের কন্টেন্ট ---")
print(content)

# ---- ফাইল লাইন-বাই-লাইন পড়া (বড় ফাইলের জন্য বেশি efficient) ----
print("--- লাইন বাই লাইন পড়া ---")
with open(file_path, "r", encoding="utf-8") as f:
    for line_number, line in enumerate(f, start=1):     # start=1 -> ১ থেকে গণনা শুরু
        print(f"লাইন {line_number}: {line.strip()}")     # strip() দিয়ে শেষের \n বাদ দেওয়া

# ---- readlines() দিয়ে সব লাইন একটি লিস্টে নেওয়া ----
with open(file_path, "r", encoding="utf-8") as f:
    lines = f.readlines()
print(f"\nমোট লাইন সংখ্যা: {len(lines)}")

# ---- বাস্তব উদাহরণ: লগ ফাইলে এন্ট্রি যোগ করা ----
log_file = os.path.join(folder, "app.log")

def write_log(message):
    """অ্যাপের কোনো কাজ হলে তার লগ ফাইলে যোগ করে (append mode ব্যবহার করে)।"""
    with open(log_file, "a", encoding="utf-8") as f:
        f.write(f"[LOG] {message}\n")

write_log("অ্যাপ চালু হয়েছে")
write_log("ইউজার লগইন করেছে")
write_log("ডেটা সেভ হয়েছে")

print(f"\n--- লগ ফাইলের কন্টেন্ট ({log_file}) ---")
with open(log_file, "r", encoding="utf-8") as f:
    print(f.read())

# ---- ফাইল আছে কিনা চেক করা (C#: File.Exists()) ----
print("notes.txt ফাইল আছে কিনা:", os.path.exists(file_path))

# ---- পরিষ্কার করার জন্য (ঐচ্ছিক) -- ডেমো ফাইলগুলো মুছে ফেলা ----
# os.remove(file_path)
# os.remove(log_file)
# উপরের দুই লাইন uncomment করলে ডেমো ফাইলগুলো মুছে যাবে।
