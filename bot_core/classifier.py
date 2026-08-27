# bot_core/classifier.py
from .database import BotDatabase
from rapidfuzz import process, fuzz

class BotClassifier:
    def __init__(self):
        self.db = BotDatabase()
        # تحديد حد أدنى لنسبة قبول التشابه (70% فما فوق يعتبر تطابق ذكي)
        self.threshold = 70 

    def clean_text(self, text: str) -> str:
        if not text:
            return ""
        return text.strip().lower()

    def get_response(self, user_input: str) -> dict:
        cleaned_input = self.clean_text(user_input)

        # 1. فحص الأزرار
        if cleaned_input in self.db.menus:
            if cleaned_input == "back_to_main":
                return self.db.menus["MAIN_MENU"]
            return self.db.menus[cleaned_input]

        # 2. فحص كلمات الدعم الفني (Fuzzy Matching)
        best_match_menu = None
        highest_score = 0
        for rule in self.db.keyword_rules:
            for key in rule["keys"]:
                score = fuzz.partial_ratio(key, cleaned_input)
                if score > highest_score:
                    highest_score = score
                    best_match_menu = rule["target_menu"]

        if highest_score >= self.threshold and best_match_menu:
            return self.db.menus[best_match_menu]

       # 3. ميزة البحث في المنتجات عبر الاستعلام من الدالة
        # نرسل الكلمة للدالة وهي تتكفل بالبحث سواء كانت المنتجات 4 أو 100 ألف منتج
        matched_products = self.db.search_products_in_db(cleaned_input)

        if matched_products:
            options_buttons = []
            for p in matched_products:
                options_buttons.append({"id": f"buy_{p['name']}", "text": f"🛒 إضافة {p['name']} ({p['price']})"})
            
            return {
                "text": f"بحثت لك في المستودع ووجدت هذه المنتجات لـ '{user_input}':",
                "options": options_buttons
            }

        # 4. الرد الافتراضي في حال عدم وجود منتجات أو كلمات دعم
        return {
            "text": "لم أفهم استفسارك بدقة ولم أجد منتجات مطابقة. يرجى الاختيار من القائمة لمساعدتك:",
            "options": self.db.menus["MAIN_MENU"]["options"]
        }