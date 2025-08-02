"""
Burmese Language Test Cases
Each test case has input, expected output, and metadata
"""

burmese_test_cases = [
    {
        "id": "grammar_001",
        "category": "grammar",
        "input": "ကျွန်တော် ကျောင်းသို့ သွားတယ်။ ဒီစာကြောင်းရဲ့ ကြိယာက ဘာလဲ?",
        "expected": "သွားတယ်",
        "description": "Identify verb in Burmese sentence",
        "difficulty": "easy"
    },
    {
        "id": "translation_001", 
        "category": "translation",
        "input": "Translate to English: မင်္ဂလာပါ",
        "expected": "Hello",
        "description": "Basic Burmese greeting translation",
        "difficulty": "easy"
    },
    {
        "id": "sentiment_001",
        "category": "sentiment", 
        "input": "ဒီစာသားရဲ့ စိတ်ခံစားမှုက ဘာလဲ: ဒီနေ့ အရမ်းပျော်တယ်",
        "expected": "positive",
        "description": "Sentiment analysis of happy statement",
        "difficulty": "medium"
    },
    {
        "id": "cultural_001",
        "category": "cultural_context",
        "input": "မြန်မာနိုင်ငံမှာ ရေလှူပွဲက ဘယ်လမှာ ကျင်းပလဲ?",
        "expected": "ဧပြီလ",
        "description": "Water festival timing in Myanmar",
        "difficulty": "medium"
    },
    {
        "id": "comprehension_001",
        "category": "comprehension",
        "input": "မာလာ စျေးကွက်မှာ ပန်းသီး ၃ လုံး ဝယ်ခဲ့တယ်။ တစ်လုံးကို သူငယ်ချင်းကို ပေးခဲ့ရင် ဘယ်နှစ်လုံး ကျန်မလဲ?",
        "expected": "၂ လုံး",
        "description": "Simple math word problem in Burmese",
        "difficulty": "easy"
    }
]

# Human evaluators can add more test cases here
custom_test_cases = []
