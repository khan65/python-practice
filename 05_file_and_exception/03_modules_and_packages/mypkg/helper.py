# helper.py
# এটি "mypkg" প্যাকেজের ভেতরের একটি মডিউল।
# টপিক: Modules
# ------------------------------------------------------
# C# vs Python:
#   C#     -> আলাদা .cs ফাইল, namespace দিয়ে সংগঠিত, using দিয়ে ইমপোর্ট করা হয়।
#   Python -> যেকোনো .py ফাইলই একটি "module"। ফোল্ডারে __init__.py থাকলে সেটা "package" হয়ে যায়।
#              import দিয়ে অন্য ফাইলের ফাংশন/ক্লাস ব্যবহার করা যায়।

def add(a, b):
    """দুটি সংখ্যা যোগ করে।"""
    return a + b

def multiply(a, b):
    """দুটি সংখ্যা গুণ করে।"""
    return a * b

class Greeter:
    """একটি সাধারণ ক্লাস, প্যাকেজ থেকে ক্লাস ইমপোর্টের উদাহরণের জন্য।"""

    def __init__(self, name):
        self.name = name

    def greet(self):
        return f"হ্যালো, {self.name}! এই মেসেজটি mypkg.helper মডিউল থেকে এসেছে।"
