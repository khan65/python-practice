# Python শেখা — Week 1 (C# ডেভেলপারদের জন্য)

এই রিপোজিটরিতে C# এর ব্যাকগ্রাউন্ড নিয়ে Python শেখার জন্য প্রথম সপ্তাহের কোড ও উদাহরণ আছে। প্রতিটি ফাইল স্বয়ংসম্পূর্ণ, প্রচুর কমেন্ট সহ, এবং সরাসরি রান করলেই আউটপুট দেখা যায়।

## ফোল্ডার অর্ডার (এই ক্রমে পড়ুন)

| ক্রম | ফোল্ডার | বিষয় |
|---|---|---|
| ১ | [01_basics/](01_basics/README.md) | Variables, Conditionals, Loops, Functions |
| ২ | [02_data_structures/](02_data_structures/README.md) | List, Tuple, Dict, Set |
| ৩ | [03_oop/](03_oop/README.md) | Class, `__init__`, Inheritance |
| ৪ | [04_python_specific/](04_python_specific/README.md) | List Comprehension, Lambda, Decorators |
| ৫ | [05_file_and_exception/](05_file_and_exception/README.md) | File Handling, Exception Handling, Modules ও Packages |

প্রতিটি ফোল্ডারের ভেতরে নিজস্ব README.md আছে যেখানে সেই ফোল্ডারের ফাইলগুলো কী অর্ডারে পড়তে হবে তা লেখা আছে।

## কীভাবে রান করবেন
প্রতিটি ফাইল আলাদাভাবে রান করা যায়:
```bash
python 01_basics/01_variables.py
python 02_data_structures/01_list.py
python 03_oop/01_class_inheritance.py
python 04_python_specific/03_decorators.py
python 05_file_and_exception/02_exception_handling.py
```
(ব্যতিক্রম: `05_file_and_exception/03_modules_and_packages/main.py` রান করার আগে সেই ফোল্ডারে `cd` করে যেতে হবে, কারণ এটি লোকাল প্যাকেজ ইমপোর্ট করে।)

## C# থেকে Python — মূল পার্থক্যগুলোর সংক্ষিপ্ত সারাংশ
- **ব্লক**: C# এ `{}`, Python এ **indentation** (স্পেস দিয়ে ব্লক বোঝানো হয়, এটাই সিনট্যাক্সের অংশ)
- **টাইপিং**: C# static typing, Python dynamic typing (type hint ঐচ্ছিক, রানটাইমে enforce হয় না)
- **সেমিকোলন**: Python এ লাইনের শেষে `;` লাগে না
- **কনস্ট্রাক্টর**: C# এ ক্লাসের নামে, Python এ সবসময় `__init__`, প্রথম প্যারামিটার `self`
- **Access modifier**: C# এ `public`/`private` কীওয়ার্ড, Python এ কনভেনশন (`_protected`, `__private`)
- **Collection**: `List<T>` → `list`, `Dictionary<K,V>` → `dict`, `HashSet<T>` → `set`
- **Lambda**: C# `(a,b) => a+b` ≈ Python `lambda a, b: a + b`
- **Exception**: গঠন প্রায় একই (`try/except/finally` ≈ `try/catch/finally`), কিন্তু exception class ও `raise`/`throw` এর নাম আলাদা
- **Resource management**: C# `using` ≈ Python `with` (context manager)

এই সারাংশ প্রতিটি ফাইলের কমেন্টে আরও বিস্তারিতভাবে ব্যাখ্যা করা আছে।
