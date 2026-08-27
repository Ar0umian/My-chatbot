import logging
from logging.handlers import RotatingFileHandler
from flask import Flask, request, jsonify
from bot_core import BotClassifier

# 1. إعداد نظام تسجيل الأخطاء والعمليات (Search Bot Logger)
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger('SearchBotLogger')

# تحديد مسار حفظ الملف وحمايته من التضخم (الحد الأقصى للملف 2 ميجابايت، ويحتفظ بنسخة احتياطية واحدة)
file_handler = RotatingFileHandler('bot_search_activity.log', maxBytes=2*1024*1024, backupCount=1)

# تحديد شكل وطريقة كتابة السجل (الوقت - مستوى الخطأ - الرسالة)
formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')
file_handler.setFormatter(formatter)
logger.addHandler(file_handler)


app = Flask(__name__)

# منع Flask من تحويل الحروف العربية إلى رموز Unicode
app.json.ensure_ascii = False 

# استدعاء كلاس تصنيف النصوص وتجهيز البوت للعمل
bot = BotClassifier()

@app.route('/api/chat', methods=['POST'])
def chat_endpoint():
    """
    نقطة الاتصال (Endpoint) لنسخة البحث المتقدمة.
    تستقبل الرسائل وتبحث في المنتجات أو تتوجه لشجرة الدعم الفني.
    """
    # 1. التحقق من أن البيانات القادمة هي JSON
    if not request.is_json:
        logger.warning("[Search Bot] Rejected non-JSON request.") # تسجيل تحذير في السجل
        return jsonify({
            "status": "error",
            "message": "Content-Type must be application/json"
        }), 400

    data = request.get_json()

    # 2. التحقق من وجود حقل الرسالة 'message' وعدم فراغه
    user_message = data.get('message', '').strip()
    if not user_message:
        logger.warning("[Search Bot] Rejected request: 'message' field is empty or missing.") # تسجيل تحذير
        return jsonify({
            "status": "error",
            "message": "The 'message' field is required and cannot be empty."
        }), 400

    try:
        # تسجيل وصول استعلام المستخدم بنجاح وبدء المعالجة
        logger.info(f"[Search Bot] Incoming query: '{user_message}'")

        # إرسال مدخل المستخدم (نص أو ID زر) إلى البوت
        bot_output = bot.get_response(user_message)
        
        # استخراج مصفوفة الخيارات للتحقق منها قبل إرسال الرد
        options = bot_output.get("options", [])

        # تتبع ذكي: معرفة هل الرد يحتوي على منتجات للبيع أم خيارات دعم فني لتسجيلها في الـ Log
        if options and any(str(opt.get('id', '')).startswith('buy_') for opt in options):
            logger.info(f"[Catalog Match] Found and displayed products for query: '{user_message}'")
        else:
            logger.info(f"[Support Tree Match] Processed support flow for: '{user_message}'")

        # استخدام .get() مع مصفوفة فارغة كقيمة افتراضية لمنع حدوث KeyError إذا لم تكن هناك أزرار
        return jsonify({
            "status": "success",
            "data": {
                "text": bot_output.get("text", ""),
                "options": options
            }
        }), 200

    except Exception as e:
        # تسجيل الأخطاء غير المتوقعة (مثل مشاكل قاعدة البيانات أو الفلترة) بالسطر والدقيقة لحماية السيرفر من الانهيار
        logger.error(f"[Search Bot Critical Error] Failed to process message: {str(e)}", exc_info=True)
        return jsonify({
            "status": "error",
            "message": "An internal server error occurred."
        }), 500

if __name__ == '__main__':
    # تشغيل السيرفر على بورت 5050 المستقر في الماك
    app.run(host='0.0.0.0', port=5050, debug=True)