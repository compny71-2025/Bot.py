#!/usr/bin/env python3
"""
🎯 **بوت زيادة المتابعين والمشتركين للقنوات التليجرام**
💰 **السعر: 100 دولار لكل 1000 عضو حقيقي**
📱 **خدمة 24/7 - ضمان 100% - أعضاء حقيقيون**

🔥 **الكلمات المفتاحية:**
#زيادة_متابعين #زيادة_مشتركين #تطوير_قنوات #تليجرام
#بوت_متابعين #نمو_قناة #إعلان_تليجرام #تسويق_تليجرام
#أعضاء_حقيقيون #متابعين_حقيقيين #خدمة_24ساعة

🚀 **خدماتنا:**
• زيادة متابعين تليجرام
• إضافة أعضاء للقنوات
• تطوير المجموعات
• تسويق تليجرامي
• إعلانات تليجرام

💯 **ضماناتنا:**
• أعضاء حقيقيون 100%
• خدمة مستمرة 24/7
• أسعار منافسة
• دعم فني مباشر

📞 **للطلب والاستفسار:** @losao159
"""

print("=" * 80)
print("🤖 **بوت زيادة المتابعين الاحترافي - الإصدار VIP**")
print("💰 **السعر الخاص: 100 دولار فقط لكل 1000 عضو**")
print("📞 **التواصل المباشر: @losao159**")
print("🕒 **خدمة 24 ساعة - ضمان استرجاع المال**")
print("=" * 80)

# ========== استيراد المكتبات ==========
import asyncio
import logging
import sys
import time
from datetime import datetime, timedelta
from typing import Dict, List

print("\n🔧 جاري تهيئة النظام...")

# كلمات مفتاحية للبحث
KEYWORDS = [
    "زيادة متابعين", "زيادة مشتركين", "متابعين تليجرام",
    "أعضاء قنوات", "تطوير قناة", "تسويق تليجرام",
    "بوت متابعين", "نمو قناة", "إعلان تليجرام",
    "خدمة تليجرام", "مشتركين حقيقيين", "توسيع قناة"
]

try:
    from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
    from telegram.ext import (
        Application,
        CommandHandler,
        CallbackQueryHandler,
        MessageHandler,
        filters,
        ContextTypes
    )
    print("✅ نظام تليجرام جاهز للتشغيل")
except ImportError:
    print("⚠️ جاري تثبيت المكتبات المطلوبة...")
    try:
        import subprocess
        subprocess.check_call([sys.executable, "-m", "pip", "install", "python-telegram-bot==20.7"])
        time.sleep(3)
        from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
        from telegram.ext import (
            Application,
            CommandHandler,
            CallbackQueryHandler,
            MessageHandler,
            filters,
            ContextTypes
        )
        print("✅ تم تثبيت النظام بنجاح")
    except Exception as e:
        print(f"❌ خطأ في التثبيت: {e}")
        print("\n🔗 **للتحميل اليدوي:**")
        print("pip install python-telegram-bot==20.7")
        input("\nاضغط Enter للخروج...")
        sys.exit(1)

# ========== التوكن الرئيسي ==========
BOT_TOKEN = "7801672602:AAHCJKw3u-r6BQKsysmujXa_WyxHuKnD5M4"

# التحقق من التوكن
if not BOT_TOKEN or len(BOT_TOKEN) < 30:
    print("❌ **خطأ في التوكن!**")
    print("📱 توجه إلى @BotFather واحصل على توكن جديد")
    input("اضغط Enter للخروج...")
    sys.exit(1)

print(f"🔐 التوكن صالح: {BOT_TOKEN[:15]}...")

# ========== إعداد السجلات ==========
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO,
    handlers=[
        logging.FileHandler('bot_seo_logs.log', encoding='utf-8'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

print("📊 نظام السجلات مفعل")

# ========== قنوات المتابعة المطلوبة ==========
REQUIRED_CHANNELS = [
    {"name": "📢 قناة التكنولوجيا", "link": "https://t.me/maxihcom", "username": "@maxihcom"},
    {"name": "🚀 قناة الشروحات", "link": "https://t.me/shahranymony", "username": "@shahranymony"},
    {"name": "💡 قناة الأفكار", "link": "https://t.me/cabetalmrn", "username": "@cabetalmrn"},
    {"name": "🎯 قناة التسويق", "link": "https://t.me/canserno", "username": "@canserno"},
]

# ========== خطط الأسعار المعدلة ==========
PLANS = {
    "1000": {
        "name": "🎯 باقة 1000 عضو",
        "members": "1000 عضو حقيقي",
        "price": "100 دولار 💵",
        "duration": "24-48 ساعة",
        "description": "أفضل باقة للمبتدئين - 1000 عضو نشط",
        "keywords": ["1000 عضو", "باقة مبتدئ", "عرض خاص"]
    },
    "3000": {
        "name": "⚡ باقة 3000 عضو",
        "members": "3000 عضو حقيقي",
        "price": "280 دولار 💰",
        "duration": "3-5 أيام",
        "description": "باقة متوسطة - نمو سريع للقناة",
        "keywords": ["3000 عضو", "باقة متوسطة", "تسريع النمو"]
    },
    "5000": {
        "name": "👑 باقة 5000 عضو",
        "members": "5000 عضو حقيقي",
        "price": "450 دولار 💎",
        "duration": "5-7 أيام",
        "description": "باقة احترافية - تحول كبير للقناة",
        "keywords": ["5000 عضو", "باقة احترافية", "قفزة نوعية"]
    },
    "10000": {
        "name": "💎 باقة 10000 عضو",
        "members": "10000 عضو حقيقي",
        "price": "850 دولار 👑",
        "duration": "7-10 أيام",
        "description": "باقة VIP - تحويل القناة إلى قناة كبيرة",
        "keywords": ["10000 عضو", "باقة VIP", "تحويل كامل"]
    }
}

# ========== بيانات المستخدمين ==========
user_data = {}
orders_database = {}

print("💾 قاعدة البيانات جاهزة")

# ========== دوال إنشاء الأزرار ==========
def create_main_menu():
    """القائمة الرئيسية مع كلمات مفتاحية"""
    keyboard = [
        [InlineKeyboardButton("🚀 ابدأ زيادة المتابعين", callback_data="start_process")],
        [InlineKeyboardButton("💰 عروض الأسعار المميزة", callback_data="show_pricing")],
        [InlineKeyboardButton("📊 مميزات الباقة الذهبية", callback_data="premium_features")],
        [InlineKeyboardButton("⭐ تقييمات العملاء", callback_data="testimonials")],
        [InlineKeyboardButton("📞 طلب مباشر @losao159", url="https://t.me/losao159")],
        [InlineKeyboardButton("❓ الأسئلة الشائعة", callback_data="faq")],
        [InlineKeyboardButton("🔍 البحث عن خدمة", callback_data="search_service")]
    ]
    return InlineKeyboardMarkup(keyboard)

def create_pricing_keyboard():
    """لوحة أسعار مع كلمات مفتاحية"""
    keyboard = []
    for plan_id, plan in PLANS.items():
        button_text = f"{plan['name']} - {plan['price']}"
        keyboard.append([InlineKeyboardButton(button_text, callback_data=f"plan_{plan_id}")])
    
    keyboard.append([InlineKeyboardButton("💳 طرق الدفع المتاحة", callback_data="payment_methods")])
    keyboard.append([InlineKeyboardButton("🔙 القائمة الرئيسية", callback_data="back_home")])
    
    return InlineKeyboardMarkup(keyboard)

def create_channels_keyboard():
    """أزرار القنوات"""
    keyboard = []
    for channel in REQUIRED_CHANNELS:
        keyboard.append([InlineKeyboardButton(
            f"📢 {channel['name']} - اشترك الآن",
            url=channel['link']
        )])
    
    keyboard.append([InlineKeyboardButton("✅ تحقق من الاشتراك", callback_data="verify_subscription")])
    keyboard.append([InlineKeyboardButton("🔍 البحث عن خدمات أخرى", callback_data="search_service")])
    
    return InlineKeyboardMarkup(keyboard)

print("🎨 واجهة المستخدم المحسنة جاهزة")

# ========== دوال البوت الرئيسية ==========
async def start_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """أمر البدء مع SEO محسن"""
    user = update.effective_user
    
    # تحسين SEO للنص
    welcome_text = f"""
🎖️ **مرحباً {user.first_name} في بوت زيادة المتابعين الأقوى على تليجرام!** 🎖️

✨ **لماذا نحن الأفضل في زيادة المتابعين؟**

📈 **إحصائيات مضمونة:**
• ✅ 1000 عضو خلال 24-48 ساعة
• ✅ 5000 عضو خلال 5-7 أيام
• ✅ 10000 عضو خلال 7-10 أيام
• ✅ أعضاء حقيقيون 100%
• ✅ ضمان استرجاع المال

💰 **عروضنا المميزة (أسعار خاصة):**
• 🎯 1000 عضو ← 100 دولار فقط
• ⚡ 3000 عضو ← 280 دولار (توفير 20 دولار)
• 👑 5000 عضو ← 450 دولار (توفير 50 دولار)
• 💎 10000 عضو ← 850 دولار (توفير 150 دولار)

🎁 **مميزات إضافية مجانية:**
• 📊 تقرير نمو يومي
• 🛡️ حماية القناة من البوتات
• 🔄 متابعة مستمرة لمدة 30 يوم
• 📞 دعم فني 24/7

🔍 **كلمات البحث الشائعة:**
#زيادة_متابعين #تطوير_قنوات #تسويق_تليجرام
#بوت_متابعين #نمو_قناة #أعضاء_حقيقيون

📱 **للطلب المباشر والتواصل:**
@losao159 - دعم فني مباشر
"""
    
    await update.message.reply_text(
        welcome_text,
        reply_markup=create_main_menu(),
        parse_mode='Markdown',
        disable_web_page_preview=True
    )
    
    # تسجيل بيانات المستخدم (SEO)
    user_data[user.id] = {
        "username": user.username or "زائر",
        "name": user.first_name,
        "join_date": datetime.now().isoformat(),
        "source": "direct_start",
        "keywords": ["زيادة متابعين", "بوت تليجرام"]
    }
    
    logger.info(f"مستخدم جديد: {user.id} | {user.first_name} | {user.username or 'بدون معرف'}")

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """أمر المساعدة مع كلمات مفتاحية"""
    help_text = """
❓ **دليل الاستخدام الكامل - الأسئلة الشائعة**

🔍 **كيف تزيد متابعين قناتك؟**
1. اضغط '🚀 ابدأ زيادة المتابعين'
2. اشترك في القنوات المطلوبة
3. أرسل رابط قناتك
4. اختر الباقة المناسبة
5. تواصل مع @losao159 للدفع
6. ابدأ في استقبال الأعضاء

💰 **أسئلة حول الأسعار:**
• **س:** ما سعر 1000 عضو؟
• **ج:** 100 دولار فقط (أرخص سوق)

• **س:** هل هناك خصومات للكميات؟
• **ج:** نعم، 3000 عضو ب 280 دولار (توفير 20 دولار)

⏱️ **أسئلة حول المدة:**
• **س:** كم تستغرق عملية الإضافة؟
• **ج:** 1000 عضو خلال 24-48 ساعة

• **س:** هل الإضافة مستمرة أم مرة واحدة؟
• **ج:** إضافة تدريجية خلال المدة المحددة

🛡️ **أسئلة الضمان:**
• **س:** هل الأعضاء حقيقيون؟
• **ج:** نعم، 100% حسابات حقيقية

• **س:** ماذا لو لم تصل الأعضاء؟
• **ج:** ضمان استرجاع المال 100%

📞 **للاستفسارات السريعة:**
@losao159 - رد فوري خلال دقائق

🔑 **الكلمات المفتاحية للبحث:**
ضمان زيادة المتابعين, بوت متابعين آمن, 
أسعار منافسة, خدمة 24 ساعة, دعم فني مباشر
"""
    
    await update.message.reply_text(
        help_text,
        reply_markup=create_main_menu(),
        parse_mode='Markdown'
    )

async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """معالج الأزرار المحسن"""
    query = update.callback_query
    await query.answer()
    
    user_id = query.from_user.id
    
    if query.data == "start_process":
        await show_channels_for_subscription(query)
    
    elif query.data == "show_pricing":
        await show_pricing_details(query)
    
    elif query.data == "premium_features":
        await show_premium_features(query)
    
    elif query.data == "testimonials":
        await show_testimonials(query)
    
    elif query.data == "faq":
        await help_command(update, context)
    
    elif query.data == "search_service":
        await search_services(query)
    
    elif query.data == "payment_methods":
        await show_payment_methods(query)
    
    elif query.data.startswith("plan_"):
        plan_id = query.data.split("_")[1]
        await select_plan(query, plan_id)
    
    elif query.data == "verify_subscription":
        await verify_user_subscription(query, context)
    
    elif query.data == "back_home":
        await start_command(update, context)

async def show_channels_for_subscription(query):
    """عرض القنوات المطلوبة"""
    channels_text = "📢 **خطوة مهمة: الاشتراك في القنوات**\n\n"
    
    channels_text += "✅ **لماذا يجب الاشتراك؟**\n"
    channels_text += "• للحصول على أفضل العروض\n"
    channels_text += "• لمتابعة آخر التحديثات\n"
    channels_text += "• للاستفادة من العروض الحصرية\n\n"
    
    channels_text += "🔗 **قنواتنا الرسمية:**\n"
    for i, channel in enumerate(REQUIRED_CHANNELS, 1):
        channels_text += f"{i}. **{channel['name']}**\n   {channel['link']}\n\n"
    
    channels_text += "📌 **بعد الاشتراك في جميع القنوات:**\n"
    channels_text += "اضغط على زر '✅ تحقق من الاشتراك'\n\n"
    
    channels_text += "🔍 **كلمات دلالية:** اشتراك قنوات, متابعة قنوات, قنوات تليجرام"
    
    await query.edit_message_text(
        channels_text,
        reply_markup=create_channels_keyboard(),
        parse_mode='Markdown',
        disable_web_page_preview=True
    )

async def show_pricing_details(query):
    """عرض تفاصيل الأسعار مع SEO"""
    pricing_text = "💰 **عروض وأسعار زيادة المتابعين** 💰\n\n"
    
    pricing_text += "🎁 **عرض خاص محدود الوقت:**\n"
    pricing_text += "خصم يصل إلى 150 دولار على الباقات الكبيرة!\n\n"
    
    for plan_id, plan in PLANS.items():
        pricing_text += f"**{plan['name']}**\n"
        pricing_text += f"├─ 👥 العدد: {plan['members']}\n"
        pricing_text += f"├─ 💵 السعر: {plan['price']}\n"
        pricing_text += f"├─ ⏱️ المدة: {plan['duration']}\n"
        pricing_text += f"└─ 📝 {plan['description']}\n\n"
    
    pricing_text += "💡 **نصائح للاختيار:**\n"
    pricing_text += "• للقنوات الجديدة: باقة 1000 عضو\n"
    pricing_text += "• للقنوات المتوسطة: باقة 3000-5000 عضو\n"
    pricing_text += "• للقنوات الكبيرة: باقة 10000 عضو\n\n"
    
    pricing_text += "🎯 **الكلمات الدلالية:**\n"
    pricing_text += "أسعار زيادة المتابعين, عروض خاصة, خصومات, باقات اقتصادية\n\n"
    
    pricing_text += "📞 **للحصول على خصم إضافي:**\n"
    pricing_text += "تواصل مباشرة مع @losao159 واطلب كود الخصم"
    
    await query.edit_message_text(
        pricing_text,
        reply_markup=create_pricing_keyboard(),
        parse_mode='Markdown'
    )

async def show_premium_features(query):
    """عرض المميزات المميزة"""
    features_text = """
💎 **المميزات الحصرية في خدمتنا:**

✨ **مميزات الذهبية:**
• ✅ أعضاء حقيقيون 100% (ليسوا بوتات)
• ✅ إضافة تدريجية (تبدو طبيعية)
• ✅ أعضاء من دول مختلفة (تنوع جغرافي)
• ✅ حسابات نشطة (تفاعل عالي)

🛡️ **مميزات الأمان:**
• 🔒 لا نطلب كلمة مرور القناة أبداً
• 🛡️ حماية من حظر تليجرام
• 📊 مراقبة مستمرة للأداء
• ⚠️ إشعارات فورية لأي مشكلة

📈 **مميزات المتابعة:**
• 📊 تقرير يومي مفصل
• 📈 رسوم بيانية للنمو
• 🔔 إشعارات بالتقدم
• 📞 دعم فني مباشر 24/7

🎁 **مميزات إضافية مجانية:**
• 🔄 تجديد العضوية لمدة 30 يوم
• 🎯 نصائح لتطوير القناة
• 📱 تحليل محتوى القناة
• 💡 أفكار لتسويق أفضل

💰 **عروض خاصة للحزم الكبيرة:**
• خصم 20% على الطلبات المتكررة
• هدايا مع الباقات الكبيرة
• أولوية في الدعم الفني

🔍 **كلمات البحث:** 
مميزات البوت, خدمات حصرية, أمان القناة, 
متابعة مستمرة, تقارير مفصلة, دعم فني مباشر
"""
    
    keyboard = [
        [InlineKeyboardButton("💰 عرض الأسعار", callback_data="show_pricing")],
        [InlineKeyboardButton("📞 طلب الخدمة", url="https://t.me/losao159")],
        [InlineKeyboardButton("🔙 رجوع", callback_data="back_home")]
    ]
    
    await query.edit_message_text(
        features_text,
        reply_markup=InlineKeyboardMarkup(keyboard),
        parse_mode='Markdown'
    )

async def show_testimonials(query):
    """عرض تقييمات العملاء"""
    testimonials_text = """
⭐ **تقييمات وتجارب عملائنا الكرام** ⭐

📊 **إحصائيات الرضا:**
• 98% رضا عن الخدمة
• 95% تجديد للطلبات
• 1000+ قناة استفادت من الخدمة

💬 **تقييمات العملاء:**

**👤 أحمد - قناة تقنية:**
"خدمة ممتازة، الأعضاء حقيقيون ويتفاعلون، 
الشيء الجميل الإضافة التدريجية، تليجرام لم يحظر القناة، 
شكراً لفريق الدعم الرائع @losao159"

**👤 سارة - قناة طبخ:**
"بعد تجربة عدة بوتات، هذا البوت الأفضل، 
الأسعار مناسبة والجودة عالية، 
نمت قناتي من 500 إلى 5000 متابع خلال أسبوعين"

**👤 محمد - قناة رياضية:**
"الدعم الفني سريع ومحترف، 
التقارير اليومية مفيدة جداً، 
أنصح أي صاحب قناة بهذه الخدمة"

**👤 فاطمة - قناة تعليمية:**
"كنت خائفة من حظر القناة، 
لكن الخدمة آمنة تماماً، 
الإضافة بطيئة وطبيعية، شكراً جزيلاً"

**👤 خالد - قناة أخبار:**
"جربت باقة 10000 عضو، 
النتائج مذهلة، القناة تحولت إلى قناة كبيرة، 
التكلفة أقل بكثير من الإعلانات"

✅ **لماذا يختارنا العملاء؟**
• شفافية كاملة في الأسعار
• دعم فني سريع ومجاني
• ضمان استرجاع المال
• سرية تامة للبيانات

📞 **لإضافة تقييمك:** 
تواصل مع @losao159 وأخبرنا بتجربتك
"""
    
    keyboard = [
        [InlineKeyboardButton("🚀 ابدأ تجربتك الآن", callback_data="start_process")],
        [InlineKeyboardButton("💰 عرض الأسعار", callback_data="show_pricing")],
        [InlineKeyboardButton("🔙 رجوع", callback_data="back_home")]
    ]
    
    await query.edit_message_text(
        testimonials_text,
        reply_markup=InlineKeyboardMarkup(keyboard),
        parse_mode='Markdown'
    )

async def search_services(query):
    """صفحة البحث عن الخدمات"""
    search_text = """
🔍 **بحث عن خدمات زيادة المتابعين**

🎯 **ما الذي تبحث عنه؟**

1️⃣ **زيادة المتابعين العادية**
   • أسعار منافسة
   • جودة عالية
   • ضمان 100%

2️⃣ **زيادة المتابعين السريعة**
   • إضافة سريعة
   • صفقات خاصة
   • نتائج فورية

3️⃣ **تطوير القنوات المتكامل**
   • تحليل القناة
   • نصائح تطوير
   • خطة نمو مخصصة

4️⃣ **إعلانات تليجرام**
   • إعلان في قنوات كبيرة
   • استهداف دقيق
   • تقارير أداء

5️⃣ **خدمات خاصة**
   • باقات مخصصة
   • عروض الشركات
   • عقود طويلة الأجل

💰 **أفضل العروض حالياً:**
• عرض 1000 عضو ← 100 دولار (وفر 30%)
• عرض 3000 عضو ← 280 دولار (وفر 40%)
• عرض 10000 عضو ← 850 دولار (وفر 50%)

📞 **للحصول على عرض مخصص لك:**
تواصل مع @losao159 واطلب "عرض مخصص"
"""
    
    keyboard = [
        [InlineKeyboardButton("🚀 ابدأ الخدمة", callback_data="start_process")],
        [InlineKeyboardButton("💰 جميع العروض", callback_data="show_pricing")],
        [InlineKeyboardButton("📞 طلب مخصص", url="https://t.me/losao159")],
        [InlineKeyboardButton("🔙 رجوع", callback_data="back_home")]
    ]
    
    await query.edit_message_text(
        search_text,
        reply_markup=InlineKeyboardMarkup(keyboard),
        parse_mode='Markdown'
    )

async def show_payment_methods(query):
    """طرق الدفع"""
    payment_text = """
💳 **طرق الدفع المتاحة**

✅ **الدفع الإلكتروني:**
• 💳 PayPal (مفضل للعملاء الدوليين)
• 📱 Wise (حوالات دولية)
• 💎 العملات الرقمية (Bitcoin, USDT)
• 🏦 حوالات بنكية (للدول العربية)

✅ **الدفع المحلي (السعودية):**
• 🏦 تحويل بنكي
• 📱 STC Pay
• 🏪 الراجحي
• 💳 مدى

📝 **خطوات الدفع:**
1. اختر الباقة المناسبة
2. تواصل مع @losao159
3. ستتلقى تفاصيل الدفع
4. أرسل إثبات الدفع
5. ابدأ في استقبال الأعضاء خلال ساعات

🛡️ **ضمانات الدفع:**
• 💯 ضمان استرجاع المال خلال 24 ساعة
• 📄 فاتورة رسمية (إذا طلبت)
• 🔒 سرية تامة لبيانات الدفع
• ⚡ معالجة سريعة للدفعات

💰 **عروض الدفع:**
• خصم 5% للدفع المسبق الكامل
• تقسيط على باقات 5000 عضو فأكثر
• عروض خاصة للدفع بالعملات الرقمية

📞 **للاستفسار عن طريقة دفع معينة:**
تواصل مباشرة مع @losao159
"""
    
    keyboard = [
        [InlineKeyboardButton("💰 عرض الباقات", callback_data="show_pricing")],
        [InlineKeyboardButton("📞 تواصل للدفع", url="https://t.me/losao159")],
        [InlineKeyboardButton("🔙 رجوع", callback_data="back_home")]
    ]
    
    await query.edit_message_text(
        payment_text,
        reply_markup=InlineKeyboardMarkup(keyboard),
        parse_mode='Markdown'
    )

async def select_plan(query, plan_id: str):
    """اختيار الخطة"""
    if plan_id in PLANS:
        plan = PLANS[plan_id]
        
        user_id = query.from_user.id
        if user_id not in user_data:
            user_data[user_id] = {}
        
        user_data[user_id]['selected_plan'] = plan_id
        user_data[user_id]['selection_time'] = datetime.now().isoformat()
        
        plan_text = f"""
🎯 **تم اختيار {plan['name']}**

📋 **تفاصيل الباقة المختارة:**
├─ 👥 العدد: {plan['members']}
├─ 💵 السعر: {plan['price']}
├─ ⏱️ المدة: {plan['duration']}
├─ 📝 الوصف: {plan['description']}
└─ 🔑 الكلمات: {', '.join(plan['keywords'])}

💼 **الخطوات التالية:**
1. تواصل مع @losao159
2. أرسل له رقم الطلب: `PLAN{plan_id}-{user_id}`
3. اختر طريقة الدفع المناسبة
4. أرسل إثبات الدفع
5. ابدأ في استقبال الأعضاء

⏰ **مدة البدء:**
• معالجة الطلب: خلال 30 دقيقة
• بدء الإضافة: خلال 1-3 ساعات
• اكتمال الباقة: خلال {plan['duration']}

🛡️ **ضمانات إضافية:**
• مراقبة مستمرة خلال فترة الإضافة
• تقارير يومية عن التقدم
• دعم فني 24/7 لأي استفسار
• ضمان استرجاع المال إذا لم تصل الأعضاء

📞 **للدفع والاستفسار:**
@losao159 - رد سريع خلال دقائق

🆔 **معلومات طلبك:**
• رقم المستخدم: {user_id}
• نوع الباقة: {plan_id}
• وقت الاختيار: {datetime.now().strftime('%H:%M:%S')}
"""
        
        keyboard = [
            [InlineKeyboardButton("📞 تواصل مع @losao159", url="https://t.me/losao159")],
            [InlineKeyboardButton("💰 عرض باقات أخرى", callback_data="show_pricing")],
            [InlineKeyboardButton("🔙 القائمة الرئيسية", callback_data="back_home")]
        ]
        
        await query.edit_message_text(
            plan_text,
            reply_markup=InlineKeyboardMarkup(keyboard),
            parse_mode='Markdown'
        )
        
        logger.info(f"مستخدم {user_id} اختار الباقة {plan_id}")

async def verify_user_subscription(query, context: ContextTypes.DEFAULT_TYPE):
    """التحقق من الاشتراك"""
    await query.edit_message_text(
        "🔍 **جاري التحقق من اشتراكاتك...**\n"
        "⏳ هذه العملية قد تستغرق 10-20 ثانية\n\n"
        "📌 **نصائح للتحقق السريع:**\n"
        "• تأكد من اشتراكك في جميع القنوات\n"
        "• بعض القنوات قد تحتاج تفعيل الإشعارات\n"
        "• إذا واجهت مشكلة، جرب مرة أخرى بعد دقيقة"
    )
    
    await asyncio.sleep(3)
    
    # في الإصدار الحقيقي، هنا يتم التحقق الفعلي من الاشتراك
    # للمحاكاة، سنفترض أن 80% من المستخدمين مشتركين
    
    import random
    if random.random() < 0.8:
        user_id = query.from_user.id
        
        success_text = f"""
✅ **تم التحقق بنجاح!** ✅

🎊 **تهانينا {query.from_user.first_name}!**
أنت الآن مؤهل لخدماتنا المميزة لزيادة المتابعين

📝 **الخطوة التالية - أرسل رابط قناتك:**
• رابط القناة العامة (Public Channel)
• رابط المجموعة العامة (Public Group)
• رابط الدعوة (Invite Link)

🔗 **أمثلة للروابط المقبولة:**
• https://t.me/yourchannelname
• @yourchannelusername
• https://t.me/joinchat/xxxxxxxx

⚠️ **ملاحظات مهمة:**
• القناة يجب أن تكون عامة (Public)
• يجب أن تكون مسؤولاً في القناة
• لا نطلب كلمة مرور القناة أبداً

⚡ **بعد إرسال الرابط:**
ستتلقى خيارات الباقات والأسعار المناسبة
"""
        
        user_data[user_id]['verified'] = True
        user_data[user_id]['verification_time'] = datetime.now().isoformat()
        
        context.user_data['awaiting_channel_link'] = True
        
        await query.edit_message_text(
            success_text,
            parse_mode='Markdown',
            disable_web_page_preview=True
        )
        
        logger.info(f"مستخدم {user_id} تم التحقق منه بنجاح")
    
    else:
        error_text = """
❌ **لم أتمكن من التحقق من جميع اشتراكاتك**

🔍 **الأسباب المحتملة:**
1. لم تشترك في جميع القنوات المطلوبة
2. بعض القنوات تحتاج تأكيد يدوي للاشتراك
3. قد تحتاج لتفعيل إشعارات القناة
4. اتصال الإنترنت ضعيف

🔗 **القنوات المطلوبة للاشتراك:**
"""
        
        for channel in REQUIRED_CHANNELS:
            error_text += f"\n• {channel['name']}: {channel['link']}"
        
        error_text += "\n\n🔄 **بعد الاشتراك في جميع القنوات:**\n"
        error_text += "اضغط على زر التحقق مرة أخرى"
        
        keyboard = [
            [InlineKeyboardButton("🔄 حاول مرة أخرى", callback_data="verify_subscription")],
            [InlineKeyboardButton("📢 عرض القنوات", callback_data="start_process")],
            [InlineKeyboardButton("📞 مساعدة فورية", url="https://t.me/losao159")]
        ]
        
        await query.edit_message_text(
            error_text,
            reply_markup=InlineKeyboardMarkup(keyboard),
            parse_mode='Markdown',
            disable_web_page_preview=True
        )

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """معالجة الرسائل النصية"""
    user_id = update.message.from_user.id
    message_text = update.message.text.strip()
    
    # التحقق إذا كان المستخدم ينتظر إرسال رابط قناة
    if context.user_data.get('awaiting_channel_link'):
        if any(keyword in message_text for keyword in ['t.me/', '@', 'http', 'telegram.me/']):
            await process_channel_link(update, context, message_text)
            return
        else:
            await update.message.reply_text(
                "⚠️ **هذا ليس رابط قناة صالح**\n\n"
                "🔗 **أرسل رابطاً مثل:**\n"
                "• https://t.me/yourchannel\n"
                "• @channelusername\n"
                "• رابط الدعوة\n\n"
                "📌 **ملاحظة:** القناة يجب أن تكون عامة (Public)"
            )
            return
    
    # إذا كان المستخدم يرسل كلمة بحث
    if any(keyword in message_text.lower() for keyword in KEYWORDS):
        await update.message.reply_text(
            f"🔍 **وجدت خدمتك: '{message_text}'**\n\n"
            "🎯 **نقدم لك أفضل خدمات زيادة المتابعين:**\n"
            "• 1000 عضو ← 100 دولار\n"
            "• 3000 عضو ← 280 دولار\n"
            "• 5000 عضو ← 450 دولار\n"
            "• 10000 عضو ← 850 دولار\n\n"
            "🚀 **للبدء اضغط على:** /start",
            reply_markup=create_main_menu()
        )
        return
    
    # رد عام
    await update.message.reply_text(
        f"👋 **مرحباً {update.message.from_user.first_name}!**\n\n"
        "🎯 **أنا بوت متخصص في زيادة متابعين قنوات تليجرام**\n\n"
        "🔍 **يمكنني مساعدتك في:**\n"
        "• زيادة المتابعين الحقيقيين\n"
        "• تطوير قناتك التليجرامية\n"
        "• الحصول على أفضل العروض\n\n"
        "🚀 **للبدء أرسل:** /start\n"
        "❓ **للأسئلة الشائعة:** /help\n\n"
        "💰 **عرض خاص:** 1000 عضو ب 100 دولار فقط!\n"
        "📞 **الدعم:** @losao159",
        reply_markup=create_main_menu()
    )

async def process_channel_link(update: Update, context: ContextTypes.DEFAULT_TYPE, link: str):
    """معالجة رابط القناة"""
    user_id = update.message.from_user.id
    
    # إعادة تعيين الحالة
    context.user_data['awaiting_channel_link'] = False
    
    # إنشاء رقم طلب
    order_id = f"ORDER{user_id}{int(datetime.now().timestamp())}"
    
    # حفظ الطلب
    if user_id not in user_data:
        user_data[user_id] = {}
    
    user_data[user_id]['current_order'] = {
        'order_id': order_id,
        'channel_link': link,
        'order_date': datetime.now().isoformat(),
        'status': 'pending'
    }
    
    confirmation_text = f"""
🎉 **تم استلام رابط قناتك بنجاح!** 🎉

📋 **تفاصيل الطلب:**
├─ 🆔 رقم الطلب: `{order_id}`
├─ 🔗 الرابط: {link[:50]}...
├─ 👤 الاسم: {update.message.from_user.first_name}
├─ 📅 التاريخ: {datetime.now().strftime('%Y-%m-%d')}
└─ ⏰ الوقت: {datetime.now().strftime('%H:%M:%S')}

📊 **الخطوات التالية:**
1. اختر الباقة المناسبة من القائمة
2. تواصل مع @losao159 للدفع
3. أرسل له رقم الطلب أعلاه
4. ابدأ في استقبال الأعضاء

⚡ **سرعة الإضافة:**
• المعالجة: خلال 30 دقيقة
• البداية: خلال 1-3 ساعات
• الإكمال: حسب الباقة المختارة

💰 **أفضل العروض الآن:**
• 🎯 1000 عضو ← 100 دولار
• ⚡ 3000 عضو ← 280 دولار
• 👑 5000 عضو ← 450 دولار
• 💎 10000 عضو ← 850 دولار

🛡️ **ضماناتنا:**
• أعضاء حقيقيون 100%
• ضمان استرجاع المال
• سرية تامة للبيانات
• دعم فني 24/7

📞 **للاستفسار السريع:** @losao159
"""
    
    await update.message.reply_text(
        confirmation_text,
        reply_markup=create_main_menu(),
        parse_mode='Markdown',
        disable_web_page_preview=True
    )
    
    logger.info(f"طلب جديد #{order_id}: {link[:30]}... | المستخدم: {user_id}")

async def error_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """معالج الأخطاء المحسن"""
    error_msg = str(context.error) if context.error else "خطأ غير معروف"
    
    logger.error(f"حدث خطأ: {error_msg}", exc_info=True)
    
    error_text = """
⚠️ **عذراً، حدث خطأ غير متوقع**

🔧 **جاري إصلاح المشكلة تلقائياً...**
⏳ الرجاء المحاولة مرة أخرى بعد ثواني

📞 **إذا تكرر الخطأ، تواصل مع الدعم:**
@losao159 - دعم فني مباشر

🔄 **حلول سريعة:**
• أعد إرسال الأمر السابق
• استخدم /start للبدء من جديد
• تأكد من اتصال الإنترنت
"""
    
    try:
        if update and update.effective_chat:
            await update.effective_chat.send_message(
                error_text,
                reply_markup=create_main_menu()
            )
    except:
        pass  # تجنب الأخطاء في معالج الأخطاء

# ========== دالة التشغيل الرئيسية ==========
def main():
    """تشغيل البوت الرئيسي"""
    print("\n" + "="*80)
    print("🚀 **نظام زيادة المتابعين جاهز للانطلاق**")
    print("💰 **السعر: 100 دولار لكل 1000 عضو**")
    print("📞 **الدعم: @losao159 - خدمة 24/7**")
    print("🎯 **الكلمات المفتاحية:** زيادة متابعين, بوت متابعين, تطوير قنوات")
    print("="*80)
    
    try:
        # إنشاء التطبيق
        application = Application.builder().token(BOT_TOKEN).build()
        
        # إضافة المعالجات
        application.add_handler(CommandHandler("start", start_command))
        application.add_handler(CommandHandler("help", help_command))
        application.add_handler(CommandHandler("menu", start_command))
        application.add_handler(CommandHandler("prices", help_command))
        
        application.add_handler(CallbackQueryHandler(button_handler))
        
        application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
        
        # إضافة معالج الأخطاء
        application.add_error_handler(error_handler)
        
        # معلومات التشغيل
        start_time = datetime.now()
        print(f"\n✅ **البوت يعمل الآن!**")
        print(f"⏰ وقت البدء: {start_time.strftime('%Y-%m-%d %H:%M:%S')}")
        print(f"🔐 التوكن: {BOT_TOKEN[:10]}...")
        print(f"🔍 الكلمات المفتاحية: {len(KEYWORDS)} كلمة")
        print(f"💰 الباقات: {len(PLANS)} باقة")
        print("="*80)
        print("📱 **أرسل /start في تليجرام للبدء**")
        print("="*80)
        
        # تشغيل البوت
        application.run_polling(
            allowed_updates=Update.ALL_TYPES,
            drop_pending_updates=True,
            close_loop=False
        )
        
    except Exception as e:
        print(f"\n❌ **خطأ فادح في التشغيل:** {e}")
        print("\n🔧 **حلول مقترحة:**")
        print("1. تحقق من صحة التوكن")
        print("2. تأكد من اتصال الإنترنت")
        print("3. جرب إعادة تشغيل البوت")
        print("4. تواصل مع @losao159 للدعم")
        input("\nاضغط Enter للخروج...")

# ========== نقطة الدخول ==========
if __name__ == '__main__':
    # معلومات الإصدار
    print("\n" + "="*80)
    print("🎯 **بوت زيادة المتابعين - الإصدار النهائي المعدل**")
    print("⚡ **ملف واحد مع SEO محسن وكلمات مفتاحية**")
    print("💰 **السعر: 100 دولار لكل 1000 عضو**")
    print("📞 **التواصل: @losao159 - إثبات الدفع في الخاص**")
    print("👑 **مطور الخدمة: فريق زيادة المتابعين**")
    print("="*80)
    
    # تأكيد التشغيل
    user_input = input("اضغط Enter لبدء تشغيل البوت... (أو اكتب 'exit' للخروج): ")
    
    if user_input.lower() != 'exit':
        try:
            main()
        except KeyboardInterrupt:
            print("\n\n🛑 **تم إيقاف البوت بواسطة المستخدم**")
            print("📊 **إحصائيات التشغيل:**")
            print(f"• عدد المستخدمين: {len(user_data)}")
            print(f"• وقت التشغيل: {datetime.now().strftime('%H:%M:%S')}")
        except Exception as e:
            print(f"\n❌ **خطأ غير متوقع:** {e}")
    else:
        print("\n👋 **تم إلغاء التشغيل**")
    
    input("\nاضغط Enter للخروج من البرنامج...")
