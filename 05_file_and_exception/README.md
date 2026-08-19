# 05_file_and_exception — File Handling, Exception Handling, Modules ও Packages

## কভার করা টপিক
- **File Handling** — `open()`, `with` (context manager, C# এর `using` এর মতো), read/write/append mode, লাইন-বাই-লাইন পড়া
- **Exception Handling** — `try`/`except`/`else`/`finally`, একাধিক except ব্লক, কাস্টম exception ক্লাস, `raise`
- **Modules ও Packages** — বিল্ট-ইন মডিউল (`math`, `random`), নিজের প্যাকেজ তৈরি (`__init__.py`), `import` এর বিভিন্ন ধরন

## পড়ার অর্ডার
1. `01_file_handling.py`
2. `02_exception_handling.py`
3. `03_modules_and_packages/` ফোল্ডার:
   - প্রথমে `mypkg/helper.py` ও `mypkg/__init__.py` দেখুন (প্যাকেজ কীভাবে গঠিত হয়)
   - তারপর `main.py` রান করুন

## রান করার নিয়ম
```bash
python 01_file_handling.py
python 02_exception_handling.py

# মডিউল/প্যাকেজ উদাহরণের জন্য এই ফোল্ডারে গিয়ে রান করতে হবে:
cd 03_modules_and_packages
python main.py
```
