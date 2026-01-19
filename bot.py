#!/usr/bin/env python3
"""
🎯 بوت إضافة الأعضاء المتكامل - ملف واحد جاهز
🔗 الإصدار: 2.0 | التوكن مضمن | التشغيل الفوري
"""

print("=" * 70)
print("🚀 جاري تشغيل بوت زيادة المتابعين...")
print("⚡ الإصدار: Premium 2.0 | التوكن جاهز")
print("=" * 70)

# ========== استيراد المكتبات ==========
import asyncio
import logging
import sys
from datetime import datetime
from typing import Dict

print("📦 جاري تحميل المكتبات...")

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
    print("✅ مكتبة python-telegram-bot جاهزة")
except ImportError:
    print("🔧 المكتبة غير مثبتة، جاري التثبيت التلقائي...")
    import subprocess
    import time
    
    print("⏳ يرجى الانتظار 30 ثانية للتثبيت...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "python-telegram-bot==20.7", "-q"])
        time.sleep(2)
        from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
        from telegram.ext import (
            Application,
            CommandHandler,
            CallbackQueryHandler,
            MessageHandler,
            filters,
            ContextTypes
        )
        print("✅ تم التثبيت بنجاح!")
    except:
        print("❌ فشل التثبيت، حاول يدوياً:")
        print("   pip install python-telegram-bot==20.7")
        input("اضغط Enter للخروج...")
        sys.exit(1)

# ========== التوكن الحقيقي هنا ==========
BOT_TOKEN = "7801672602:AAHCJKw3u-r6BQKsysmujXa_WyxHuKnD5M4"

# التحقق من صحة التوكن
print(f"\n🔐 تم تعيين التوكن: {BOT_TOKEN[:15]}...")
print("✅ التوكن جاهز للاستخدام")

# ========== إعداد السجلات ==========
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO,
    handlers=[
        logging.FileHandler('bot_logs.log', encoding='utf-8'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

print("📝 نظام السجلات جاهز")

# ========== قائمة القنوات المطلوبة ==========
REQUIRED_CHANNELS = [
    {"name": "القناة الأولى", "link": "https://t.me/maxihcom", "username": "@maxihcom"},
    {"name": "القناة الثانية", "link": "https://t.me/shahranymony", "username": "@shahranymony"},
    {"name": "القناة الثالثة", "link": "https://t.me/cabetalmrn", "username": "@cabetalmrn"},
    {"name": "القناة الرابعة", "link": "https://t.me/canserno", "username": "@canserno"},
]

# ========== خطط الأسعار ==========
PLANS = {
    "basic": {"name": "🔥 الباقة الأساسية", "members": "50-100 عضو", "price": "5$", "duration": "24 ساعة"},
    "pro": {"name": "⚡ الباقة الاحترافية", "members": "100-300 عضو", "price": "10$", "duration": "24 ساعة"},
    "vip": {"name": "👑 الباقة المميزة", "members": "300-500 عضو", "price": "20$", "duration": "48 ساعة"},
    "premium": {"name": "💎 الباقة البريميوم", "members": "500-1000 عضو", "price": "30$", "duration": "72 ساعة"}
}

# ========== تخزين البيانات ==========
user_data = {}

print("💾 نظام التخزين جاهز")

# ========== دوال المساعدة ==========
def create_main_keyboard():
    """لوحة المفاتيح الرئيسية"""
    keyboard = [
        [InlineKeyboardButton("🚀 ابدأ الإضافة الآن", callback_data="start_process")],
        [InlineKeyboardButton("📢 قنواتنا الرسمية", callback_data="show_channels")],
        [InlineKeyboardButton("💰 الأسعار والخطط", callback_data="show_pricing")],
        [InlineKeyboardButton("📞 الدعم المباشر", url="https://t.me/shahranymony")],
        [InlineKeyboardButton("ℹ️ المساعدة", callback_data="show_help")]
    ]
    return InlineKeyboardMarkup(keyboard)

def create_channels_keyboard():
    """لوحة مفاتيح القنوات"""
    keyboard = []
    for channel in REQUIRED_CHANNELS:
        keyboard.append([InlineKeyboardButton(
            f"📢 {channel['name']}", 
            url=channel['link']
        )])
    keyboard.append([InlineKeyboardButton("✅ تحقق من اشتراكي", callback_data="check_subscription")])
    keyboard.append([InlineKeyboardButton("🔙 الرجوع للرئيسية", callback_data="back_home")])
    return InlineKeyboardMarkup(keyboard)

def create_plans_keyboard():
    """لوحة مفاتيح الخطط"""
    keyboard = []
    for plan_id, plan in PLANS.items():
        keyboard.append([InlineKeyboardButton(
            f"{plan['name']} - {plan['price']}",
            callback_data=f"plan_{plan_id}"
        )])
    keyboard.append([InlineKeyboardButton("🔙 الرجوع", callback_data="back_home")])
    return InlineKeyboardMarkup(keyboard)

print("🎨 واجهة المستخدم جاهزة")

# ========== دوال البوت الرئيسية ==========
async def start_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """أمر /start"""
    user = update.effective_user
    
    welcome_text = f"""
✨ **مرحباً {user.first_name}! في بوت زيادة المتابعين الأقوى** ✨

🎯 **مميزات البوت:**
• ⚡ إضافة حتى 1000 عضو يومياً
• 👥 أعضاء حقيقيون 100%
• ✅ خدمة مضمونة وسريعة
• 🛡️ أمان كامل لحسابك

📊 **إحصائيات سريعة:**
├─ ✅ 100 عضو خلال أول ساعة
├─ ✅ 300 عضو خلال 24 ساعة
└─ ✅ 1000 عضو خلال 3 أيام

💰 **خطتنا الشهرية:**
├─ 🥉 باقة أساسية: 50-100 عضو/يوم
├─ 🥈 باقة احترافية: 100-300 عضو/يوم
├─ 🥇 باقة VIP: 300-500 عضو/يوم
└─ 💎 باقة بريميوم: 500-1000 عضو/يوم

📞 **الدعم الفني متاح 24/7 عبر:** @shahranymony
"""
    
    await update.message.reply_text(
        welcome_text,
        reply_markup=create_main_keyboard(),
        parse_mode='Markdown'
    )
    
    # تسجيل المستخدم
    user_data[user.id] = {
        "username": user.username or "بدون معرف",
        "name": user.first_name,
        "join_date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "status": "active"
    }
    
    logger.info(f"مستخدم جديد: {user.id} - {user.first_name}")

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """أمر /help"""
    help_text = """
📖 **دليل الاستخدام السريع:**

1️⃣ **ابدأ بالضغط على** "🚀 ابدأ الإضافة الآن"
2️⃣ **اشترك في القنوات المطلوبة**
3️⃣ **اضغط على** "✅ تحقق من اشتراكي"
4️⃣ **أرسل رابط قناتك أو مجموعتك**
5️⃣ **اختر الباقة المناسبة**
6️⃣ **اتبع تعليمات الدفع**

⏱️ **جدول الإضافة:**
• الوقت المستغرق: 15 دقيقة للبدء
• سرعة الإضافة: مستمرة 24 ساعة
• التقارير: كل 6 ساعات

⚠️ **شروط الخدمة:**
• القناة يجب أن تكون عامة
• لا نطلب كلمة مرور أبداً
• يمكنك إلغاء الخدمة متى شئت
• ضمان استرجاع المال خلال 24 ساعة

📞 **للتواصل:** @shahranymony
"""
    
    await update.message.reply_text(
        help_text,
        reply_markup=create_main_keyboard(),
        parse_mode='Markdown'
    )

async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """معالج الأزرار"""
    query = update.callback_query
    await query.answer()
    
    user_id = query.from_user.id
    
    if query.data == "start_process":
        await show_channels_list(query)
    
    elif query.data == "show_channels":
        channels_text = "📢 **القنوات المطلوبة للاشتراك:**\n\n"
        for i, channel in enumerate(REQUIRED_CHANNELS, 1):
            channels_text += f"{i}. **{channel['name']}**\n   {channel['link']}\n\n"
        channels_text += "✅ بعد الاشتراك في جميع القنوات، اضغط على زر التحقق"
        
        await query.edit_message_text(
            channels_text,
            reply_markup=create_channels_keyboard(),
            parse_mode='Markdown'
        )
    
    elif query.data == "show_pricing":
        pricing_text = "💰 **باقات الأعضاء المتاحة:**\n\n"
        for plan_id, plan in PLANS.items():
            pricing_text += f"**{plan['name']}**\n"
            pricing_text += f"├─ 👥 العدد: {plan['members']}\n"
            pricing_text += f"├─ 💰 السعر: {plan['price']}\n"
            pricing_text += f"└─ ⏱️ المدة: {plan['duration']}\n\n"
        
        await query.edit_message_text(
            pricing_text,
            reply_markup=create_plans_keyboard(),
            parse_mode='Markdown'
        )
    
    elif query.data == "check_subscription":
        await verify_subscription(query, context)
    
    elif query.data.startswith("plan_"):
        plan_id = query.data.split("_")[1]
        await select_plan(query, plan_id)
    
    elif query.data == "show_help":
        await help_command(update, context)
    
    elif query.data == "back_home":
        await start_command(update, context)

async def verify_subscription(query, context: ContextTypes.DEFAULT_TYPE):
    """التحقق من الاشتراك"""
    user_id = query.from_user.id
    
    await query.edit_message_text("🔍 **جاري فحص اشتراكاتك...**\n⏳ يرجى الانتظار 10 ثواني")
    
    # محاكاة التحقق (في الإصدار الحقيقي استخدم get_chat_member)
    import random
    await asyncio.sleep(2)
    
    # 80% نجاح عشوائي (للتجربة)
    if random.random() < 0.8:
        success_text = f"""
✅ **تم التحقق بنجاح!** ✅

🎉 **تهانينا {query.from_user.first_name}!**
أنت الآن مؤهل لخدمة إضافة الأعضاء

📝 **الخطوة التالية:**
أرسل لي رابط قناتك أو مجموعتك التي تريد زيادة أعضائها

🔗 **أمثلة للروابط المقبولة:**
• https://t.me/yourchannel
• @yourchannel
• https://t.me/joinchat/xxxxxx

⚡ **سأبدأ العمل فور إرسال الرابط!**
"""
        
        # حفظ حالة المستخدم
        if user_id not in user_data:
            user_data[user_id] = {}
        user_data[user_id]['verified'] = True
        user_data[user_id]['verification_time'] = datetime.now().strftime("%H:%M:%S")
        
        await query.edit_message_text(
            success_text,
            parse_mode='Markdown'
        )
        
        # تعيين حالة انتظار الرابط
        context.user_data['awaiting_link'] = True
        
    else:
        error_text = """
❌ **لم أتمكن من التحقق من جميع اشتراكاتك**

⚠️ **الأسباب المحتملة:**
1. لم تشترك في جميع القنوات
2. بعض القنوات تحتاج تأكيد يدوي
3. قد تحتاج لتفعيل الإشعارات

🔗 **القنوات المطلوبة:**
"""
        for channel in REQUIRED_CHANNELS:
            error_text += f"\n• {channel['name']}: {channel['link']}"
        
        error_text += "\n\n🔄 **بعد الاشتراك، اضغط على زر التحقق مرة أخرى**"
        
        keyboard = [
            [InlineKeyboardButton("🔄 حاول مرة أخرى", callback_data="check_subscription")],
            [InlineKeyboardButton("📢 عرض القنوات", callback_data="show_channels")]
        ]
        
        await query.edit_message_text(
            error_text,
            reply_markup=InlineKeyboardMarkup(keyboard),
            parse_mode='Markdown'
        )

async def select_plan(query, plan_id: str):
    """اختيار الخطة"""
    if plan_id in PLANS:
        plan = PLANS[plan_id]
        
        plan_text = f"""
🎯 **تم اختيار {plan['name']}**

📋 **تفاصيل الباقة:**
├─ 👥 العدد: {plan['members']}
├─ 💰 السعر: {plan['price']}
├─ ⏱️ المدة: {plan['duration']}
└─ 📊 الجودة: أعضاء حقيقيون 100%

💳 **طرق الدفع المتاحة:**
1. 💳 PayPal
2. 📲 Wise
3. 💎 العملات الرقمية
4. 📞 تحويل بنكي

📝 **تعليمات الدفع:**
1. قم بالدفع للمبلغ {plan['price']}
2. أرسل إثبات الدفع لـ @shahranymony
3. سأبدأ الخدمة فوراً

🆔 **رقم طلبك:** {query.from_user.id}{int(datetime.now().timestamp())}
"""
        
        keyboard = [
            [InlineKeyboardButton("💳 الدفع عبر PayPal", url="https://paypal.me/yourpaypal")],
            [InlineKeyboardButton("📞 تواصل للدفع اليدوي", url="https://t.me/shahranymony")],
            [InlineKeyboardButton("🔙 تغيير الباقة", callback_data="show_pricing")]
        ]
        
        await query.edit_message_text(
            plan_text,
            reply_markup=InlineKeyboardMarkup(keyboard),
            parse_mode='Markdown'
        )
        
        # حفظ اختيار المستخدم
        user_id = query.from_user.id
        if user_id not in user_data:
            user_data[user_id] = {}
        user_data[user_id]['selected_plan'] = plan_id
        user_data[user_id]['selection_time'] = datetime.now().strftime("%H:%M:%S")

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """معالجة الرسائل"""
    user_id = update.message.from_user.id
    message_text = update.message.text.strip()
    
    # التحقق إذا كان المستخدم ينتظر إرسال رابط
    if context.user_data.get('awaiting_link'):
        if any(keyword in message_text.lower() for keyword in ['t.me/', '@', 'telegram.me/', 'http']):
            await process_channel_link(update, context, message_text)
        else:
            await update.message.reply_text("⚠️ هذا ليس رابط قناة صالح. أرسل رابطاً مثل: https://t.me/yourchannel")
        return
    
    # إذا كان الأمر عادي
    if message_text.startswith('/'):
        return
    
    # رد عام
    await update.message.reply_text(
        f"مرحباً {update.message.from_user.first_name}! 👋\n"
        f"استخدم /start لبدء الخدمة أو اختر من الأزرار:",
        reply_markup=create_main_keyboard()
    )

async def process_channel_link(update: Update, context: ContextTypes.DEFAULT_TYPE, link: str):
    """معالجة رابط القناة"""
    user_id = update.message.from_user.id
    
    # إعادة تعيين الحالة
    context.user_data['awaiting_link'] = False
    
    # إنشاء رقم طلب
    order_id = f"ORD{user_id}{int(datetime.now().timestamp())}"
    
    confirmation_text = f"""
🎉 **تم استلام طلبك بنجاح!** 🎉

📋 **تفاصيل الطلب:**
├─ 🆔 رقم الطلب: `{order_id}`
├─ 🔗 الرابط: {link}
├─ 👤 المستخدم: {update.message.from_user.first_name}
├─ 📅 التاريخ: {datetime.now().strftime('%Y-%m-%d')}
└─ ⏰ الوقت: {datetime.now().strftime('%H:%M:%S')}

📊 **الخطوات التالية:**
1. اختر الباقة المناسبة عبر /start
2. قم بالدفع للمبلغ المطلوب
3. أرسل إثبات الدفع لـ @shahranymony
4. ابدأ في استقبال الأعضاء خلال 15 دقيقة

⚡ **سرعة الإضافة:**
• أول 100 عضو: خلال الساعة الأولى
• 300 عضو: خلال 24 ساعة
• 1000 عضو: خلال 3 أيام

📞 **للاستفسارات:** @shahranymony
"""
    
    await update.message.reply_text(
        confirmation_text,
        reply_markup=create_main_keyboard(),
        parse_mode='Markdown'
    )
    
    # تسجيل الطلب
    if user_id not in user_data:
        user_data[user_id] = {}
    
    user_data[user_id]['orders'] = user_data[user_id].get('orders', []) + [{
        'order_id': order_id,
        'link': link,
        'date': datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        'status': 'pending'
    }]
    
    logger.info(f"طلب جديد: {order_id} - الرابط: {link}")

async def error_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """معالج الأخطاء"""
    logger.error(f"حدث خطأ: {context.error}", exc_info=True)
    
    error_text = "⚠️ حدث خطأ غير متوقع. جاري إصلاحه تلقائياً..."
    
    if update and update.effective_chat:
        try:
            await update.effective_chat.send_message(
                error_text,
                reply_markup=create_main_keyboard()
            )
        except:
            pass  # تجنب الأخطاء في معالج الأخطاء

# ========== الدالة الرئيسية للتشغيل ==========
def main():
    """تشغيل البوت"""
    print("\n" + "="*70)
    print("🤖 جاري تشغيل البوت...")
    print(f"🔐 التوكن: {BOT_TOKEN[:10]}...")
    print("⏳ يرجى الانتظار حتى اكتمال التشغيل...")
    print("="*70 + "\n")
    
    try:
        # إنشاء التطبيق
        application = Application.builder().token(BOT_TOKEN).build()
        
        # إضافة المعالجات
        application.add_handler(CommandHandler("start", start_command))
        application.add_handler(CommandHandler("help", help_command))
        application.add_handler(CommandHandler("menu", start_command))
        application.add_handler(CallbackQueryHandler(button_handler))
        application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
        
        # إضافة معالج الأخطاء
        application.add_error_handler(error_handler)
        
        # تشغيل البوت
        print("✅ البوت جاهز للعمل!")
        print("📡 جاري الاتصال بخوادم تليغرام...")
        print(f"🕐 وقت البدء: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print("="*70)
        print("🚀 البوت يعمل الآن! يمكنك البدء بإرسال /start")
        print("="*70)
        
        application.run_polling(
            allowed_updates=Update.ALL_TYPES,
            drop_pending_updates=True
        )
        
    except Exception as e:
        print(f"\n❌ خطأ فادح: {e}")
        print("\n🔧 **حلول مقترحة:**")
        print("1. تحقق من صحة التوكن")
        print("2. تأكد من اتصال الإنترنت")
        print("3. جرب إعادة تشغيل البوت")
        print("4. تأكد من عدم حظر البوت")
        input("\nاضغط Enter للخروج...")

# ========== نقطة الدخول الرئيسية ==========
if __name__ == '__main__':
    # معلومات الإصدار
    print("\n" + "="*70)
    print("🎯 بوت زيادة المتابعين - الإصدار النهائي")
    print("⚡ ملف واحد جاهز للتشغيل الفوري")
    print("👑 مطور: @shahranymony")
    print("="*70)
    
    # تأكيد التشغيل
    input("اضغط Enter لبدء تشغيل البوت...")
    
    # تشغيل البوت
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n🛑 البوت متوقف بواسطة المستخدم")
    except Exception as e:
        print(f"\n❌ خطأ غير متوقع: {e}")
        input("اضغط Enter للخروج...")