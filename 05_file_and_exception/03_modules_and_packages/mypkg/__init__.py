# __init__.py
# টপিক: Packages
# ------------------------------------------------------
# C# vs Python:
#   C#     -> namespace MyApp.MyPackage { ... }  (namespace ঘোষণা করলেই হয়)
#   Python -> কোনো ফোল্ডারে __init__.py ফাইল থাকলেই সেটা Python "package" হিসেবে গণ্য হয়।
#              এই ফাইল খালি থাকতে পারে, অথবা প্যাকেজ ইমপোর্ট হওয়ার সময় যা যা চালানো
#              দরকার তা এখানে লেখা যায় (যেমন সাব-মডিউল থেকে কিছু জিনিস re-export করা)।

# এখানে helper মডিউলের কিছু জিনিস সরাসরি প্যাকেজ লেভেলে এক্সপোজ করে দিচ্ছি,
# যাতে "from mypkg import add" লেখা যায়, "from mypkg.helper import add" না লিখেও।
from .helper import add, multiply, Greeter   # relative import (একই প্যাকেজের ভেতর থেকে)

print("(mypkg প্যাকেজ লোড হলো — __init__.py চলছে)")
