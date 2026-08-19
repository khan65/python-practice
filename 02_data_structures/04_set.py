# 04_set.py
# টপিক: Set (unique/অনন্য আইটেমের সংগ্রহ)
# ------------------------------------------------------
# C# vs Python:
#   C#     -> HashSet<int> numbers = new HashSet<int>();
#   Python -> numbers = {1, 2, 3}   বা   numbers = set()
#   দুটোই একই ধারণা: duplicate value রাখে না, order নিশ্চিত না (unordered)।
#   Python এ set literal { } দিয়ে লেখা হয়, কিন্তু ফাঁকা set() লিখতে হবে {} দিয়ে না
#   (কারণ {} মানে হলো ফাঁকা dictionary)।

# ---- সেট তৈরি ----
fruits = {"আম", "কাঁঠাল", "লিচু", "আম"}    # ডুপ্লিকেট "আম" নিজে থেকেই বাদ যাবে
print("ফলের সেট (ডুপ্লিকেট বাদে):", fruits)

empty_set = set()                            # ফাঁকা সেট এভাবে বানাতে হয়
print("ফাঁকা সেট:", empty_set)

# ---- আইটেম যোগ/বিয়োগ ----
fruits.add("পেয়ারা")                        # C#: hashSet.Add()
print("\nযোগ করার পর:", fruits)

fruits.discard("লিচু")                       # নিরাপদে মুছে ফেলা (না থাকলেও এরর দেয় না)
print("বাদ দেওয়ার পর:", fruits)

# ---- membership check (খুবই দ্রুত, O(1)) ----
print("\n'আম' আছে কিনা:", "আম" in fruits)

# ---- সেট অপারেশন: union, intersection, difference ----
class_a_students = {"রাহিম", "করিম", "সুমি", "নিশাত"}
class_b_students = {"সুমি", "রুবেল", "নিশাত", "ফারিয়া"}

print("\n--- সেট অপারেশন (দুই ক্লাসের ছাত্র) ---")
print("Union (দুই ক্লাস মিলিয়ে সবাই):", class_a_students | class_b_students)
print("Intersection (দুই ক্লাসেই আছে):", class_a_students & class_b_students)
print("Difference (শুধু A ক্লাসে আছে):", class_a_students - class_b_students)
print("Symmetric difference (শুধু এক ক্লাসে আছে):", class_a_students ^ class_b_students)

# ---- বাস্তব উদাহরণ: ইউনিক ভিজিটর ট্র্যাক করা ----
website_visitors = []            # একই ইউজার একাধিকবার ভিজিট করতে পারে (list এ ডুপ্লিকেট থাকবে)
website_visitors.extend(["user1", "user2", "user1", "user3", "user2", "user1"])
print("\nমোট ভিজিট (ডুপ্লিকেট সহ):", len(website_visitors))

unique_visitors = set(website_visitors)     # list -> set কনভার্শনে ডুপ্লিকেট বাদ যায়
print("ইউনিক ভিজিটর সংখ্যা:", len(unique_visitors))
print("ইউনিক ভিজিটরদের নাম:", unique_visitors)

# ---- বাস্তব উদাহরণ: দুইটি ট্যাগ লিস্টের মধ্যে কমন ট্যাগ খুঁজে বের করা ----
blog_post_tags = {"python", "programming", "tutorial", "beginner"}
trending_tags = {"python", "ai", "tutorial", "webdev"}

common_tags = blog_post_tags & trending_tags
print("\nব্লগ পোস্টের ট্রেন্ডিং ট্যাগগুলো:", common_tags)
