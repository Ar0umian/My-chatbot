# bot_core/database.py

class BotDatabase:
    def __init__(self):
        # 1. نظام القوائم التفاعلية (الشجرة والأزرار)
        self.menus = {
            "MAIN_MENU": {
                "text": "مرحباً بك في مركز المساعدة والتوصيل! 👋\nيرجى اختيار أحد الخيارات التالية لمساعدتك سريعاً:",
                "options": [
                    {"id": "order_status", "text": "📦 تتبع وحالة الطلب الحالي"},
                    {"id": "payment_issues", "text": "💳 مشاكل الدفع والمحفظة"},
                    {"id": "cancel_order", "text": "❌ تعديل أو إلغاء طلب"},
                    {"id": "human_support", "text": "🙋 التحدث مع الدعم البشري"}
                ]
            },
            "order_status": {
                "text": "حالة طلبك الحالي: 'قيد التجهيز في المطبخ/المتجر' 🍳\nهل تريد القيام بإجراء آخر؟",
                "options": [
                    {"id": "contact_driver", "text": "📞 الاتصال بالسائق"},
                    {"id": "back_to_main", "text": "↩️ العودة للقائمة الرئيسية"}
                ]
            },
            "payment_issues": {
                "text": "الرجاء تحديد نوع المشكلة المادية التي تواجهك:",
                "options": [
                    {"id": "failed_payment", "text": "❌ تم سحب المبلغ ولم يكتمل الطلب"},
                    {"id": "wallet_refund", "text": "💰 استرداد الرصيد للمحفظة"},
                    {"id": "back_to_main", "text": "↩️ العودة للقائمة الرئيسية"}
                ]
            },
            "cancel_order": {
                "text": "⚠️ تنبيه: يمكنك إلغاء الطلب مجاناً فقط إذا لم يبدأ المتجر بتجهيزه بعد.\nهل أنت متأكد من رغبتك في الإلغاء؟",
                "options": [
                    {"id": "confirm_cancel", "text": "✅ نعم، تأكيد الإلغاء"},
                    {"id": "back_to_main", "text": "↩️ العودة للقائمة الرئيسية"}
                ]
            },
            # ردود نهائية (لا تحتوي على أزرار إضافية بل تغلق المحادثة أو توجه لإجراء)
            "human_support": {
                "text": "تم تحويلك الآن لموظف الدعم الفني. سيتم الرد عليك خلال دقيقتين..",
                "options": []
            },
            "contact_driver": {
                "text": "رقم السائق الخاص بطلبك هو: 0500000000 🚗",
                "options": [{"id": "back_to_main", "text": "↩️ العودة للقائمة الرئيسية"}]
            },
            "failed_payment": {
                "text": "لا تقلق، في حال فشل الطلب تعود المبالغ المعلقة تلقائياً لحسابك البنكي خلال 3 إلى 7 أيام عمل.",
                "options": [{"id": "back_to_main", "text": "↩️ العودة للقائمة الرئيسية"}]
            },
            "wallet_refund": {
                "text": "تم استقبال طلبك، ستظهر الأموال المستردة في محفظتك التطبيقية خلال 24 ساعة.",
                "options": [{"id": "back_to_main", "text": "↩️ العودة للقائمة الرئيسية"}]
            },
            "confirm_cancel": {
                "text": "تم إلغاء الطلب بنجاح وإعادة القيمة إلى محفظتك. نتطلع لخدمتك قريباً!",
                "options": [{"id": "back_to_main", "text": "↩️ العودة للقائمة الرئيسية"}]
            }
        }

        # 2. الكلمات المفتاحية الذكية (إذا كتب المستخدم نصاً بدلاً من الضغط على زر)
        self.keyword_rules = [
            {"keys": ["مرحبا", "هلا", "السلام", "hi", "hello", "البداية"], "target_menu": "MAIN_MENU"},
            {"keys": ["وين الطلب", "تاخر", "تتبع", "حالة", "سائق"], "target_menu": "order_status"},
            {"keys": ["فلوس", "رصيد", "دفع", "فيزا", "المبلغ"], "target_menu": "payment_issues"},
            {"keys": ["الغاء", "اكنسل", "تعديل"], "target_menu": "cancel_order"},
            {"keys": ["موظف", "انسان", "عملاء", "تكلمني"], "target_menu": "human_support"}
        ]

        # أضيفي هذا داخل كلاس BotDatabase في ملف database.py
    def search_products_in_db(self, search_query: str) -> list:
        """
        هذه الدالة هي حلقة الوصل مع قاعدة بيانات المشروع الحقيقية.
        حالياً بنخليها تسوي محاكاة، ومستقبلاً مبرمج قاعدة البيانات 
        بس يكتب هنا استعلام الـ SQL (مثل: SELECT * FROM products WHERE name LIKE ...)
        """
        
        # هذه مصفوفة مصغرة جداً للمحاكاة والتجربة فقط (Mock Data)
        mock_database = [
            {"name": "تفاح أخضر أمريكي", "price": "5 ر.س"},
            {"name": "تفاح أحمر سكري", "price": "6 ر.س"},
            {"name": "موز هندي طازج", "price": "4 ر.س"},
            {"name": "برتقال عصير", "price": "4.5 ر.س"}
        ]
        
        # البحث الفعلي (هنا نفلتر المنتجات اللي تطابق الكلمة)
        matched = []
        for prod in mock_database:
            if search_query in prod["name"]:
                matched.append(prod)
                
        return matched

