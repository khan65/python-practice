# 04_python_specific — Python এর বিশেষ ফিচারসমূহ

এই ফোল্ডারে এমন কিছু ফিচার কভার করা হয়েছে যেগুলো Python এ খুব প্রচলিত কিন্তু C# এ সরাসরি নেই (বা ভিন্নভাবে করতে হয়)।

## কভার করা টপিক
- **List Comprehension** — এক লাইনে লুপ + কন্ডিশন দিয়ে লিস্ট তৈরি (C#: LINQ `.Select()`/`.Where()`)
- **Lambda Function** — নাম-ছাড়া ছোট ফাংশন (C#: `Func<>`/lambda expression), `sorted()`/`map()`/`filter()` এর সাথে ব্যবহার
- **Decorators** — একটি ফাংশনকে wrap করে আচরণ বাড়ানো (logging, timing এর বাস্তব উদাহরণ সহ)

## পড়ার অর্ডার
1. `01_list_comprehension.py`
2. `02_lambda.py`
3. `03_decorators.py` — ধাপে ধাপে শুরু হয়েছে (প্রথমে বোঝা, তারপর ম্যানুয়াল apply, তারপর `@` সিনট্যাক্স)

রান করুন:
```bash
python 03_decorators.py
```
