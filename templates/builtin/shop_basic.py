# ============================================================
# templates/builtin/shop_basic.py
# ============================================================
# 🛍 Template "ربات فروشگاه ساده"
#
# This is a self-contained plug-in. Copy it, change the
# class name + TEMPLATE assignment, and you have a new
# template. Nothing else to edit.
# ============================================================

from templates.template_base import BotTemplate


class ShopBasicTemplate(BotTemplate):
    key = "shop_basic"
    name = "ربات فروشگاه ساده"
    description = "نمایش محصولات، تماس، درباره ما و ثبت سفارش از طریق پیام"
    icon = "🛍"
    version = "1.0.0"

    # Shop bots need higher message quota -> pricier plans.
    plan_specs = [
        {"duration": "monthly",   "name": "ماهانه",   "price": 200_000,
         "max_bots": 1, "max_users_per_bot": 5_000,  "max_monthly_messages": 30_000},
        {"duration": "quarterly", "name": "سه ماهه",  "price": 540_000,
         "max_bots": 1, "max_users_per_bot": 10_000, "max_monthly_messages": 100_000},
        {"duration": "biannual",  "name": "شش ماهه",  "price": 1_000_000,
         "max_bots": 2, "max_users_per_bot": 20_000, "max_monthly_messages": 250_000},
        {"duration": "yearly",    "name": "سالانه",   "price": 1_800_000,
         "max_bots": 3, "max_users_per_bot": 50_000, "max_monthly_messages": 600_000},
    ]

    def get_pages(self):
        return {
            "home": {
                "text": "🛍 به فروشگاه ما خوش آمدید!\nاز منوی زیر یکی را انتخاب کنید:",
                "buttons": [
                    {"text": "📦 محصولات",   "type": "text_button",
                     "action": "open_page",  "target": "products",  "row": 0},
                    {"text": "🛒 سفارش جدید","type": "text_button",
                     "action": "run_flow",   "target": "order",     "row": 0},
                    {"text": "📞 تماس",      "type": "text_button",
                     "action": "open_page",  "target": "contact",   "row": 1},
                    {"text": "ℹ️ درباره ما","type": "text_button",
                     "action": "open_page",  "target": "about",     "row": 1},
                ],
            },
            "products": {
                "text": "📦 لیست محصولات ما:\n\n"
                        "• محصول ۱ - 100,000 تومان\n"
                        "• محصول ۲ - 250,000 تومان\n"
                        "• محصول ۳ - 500,000 تومان\n\n"
                        "برای سفارش روی «🛒 سفارش جدید» بزنید.",
                "buttons": [
                    {"text": "🔙 بازگشت", "type": "text_button",
                     "action": "open_page", "target": "home"},
                ],
            },
            "contact": {
                "text": "📞 راه‌های تماس:\n"
                        "تلفن: 021-12345678\n"
                        "ایمیل: info@example.com\n"
                        "آدرس: تهران، خیابان نمونه",
                "buttons": [
                    {"text": "🔙 بازگشت", "type": "text_button",
                     "action": "open_page", "target": "home"},
                ],
            },
            "about": {
                "text": "ℹ️ درباره ما\n\n"
                        "فروشگاه ما از سال ۱۴۰۰ در خدمت شماست.\n"
                        "ارسال سریع به سراسر کشور.",
                "buttons": [
                    {"text": "🔙 بازگشت", "type": "text_button",
                     "action": "open_page", "target": "home"},
                ],
            },
        }

    def get_flows(self):
        return {
            "order": {
                "trigger": "🛒 سفارش جدید",
                "steps": [
                    {"type": "send_message", "text": "🛒 سفارش جدید - لطفاً اطلاعات زیر را بدهید."},
                    {"type": "ask_text",   "var": "product",  "prompt": "نام یا کد محصول مورد نظر؟"},
                    {"type": "ask_number", "var": "quantity", "prompt": "چه تعداد می‌خواهید؟"},
                    {"type": "ask_text",   "var": "address",  "prompt": "آدرس کامل ارسال؟"},
                    {"type": "ask_phone",  "var": "phone",    "prompt": "شماره تماس؟"},
                    {"type": "send_message",
                     "text": "✅ سفارش شما ثبت شد:\n\n"
                             "محصول: {product}\nتعداد: {quantity}\n"
                             "آدرس: {address}\nتلفن: {phone}\n\n"
                             "همکاران ما به‌زودی تماس می‌گیرند 🙏"},
                    {"type": "finish"},
                ],
            }
        }


TEMPLATE = ShopBasicTemplate()
