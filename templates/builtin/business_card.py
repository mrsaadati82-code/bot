# ============================================================
# templates/builtin/business_card.py
# ============================================================
# 🪪 Template "ربات معرفی کسب‌وکار / کارت ویزیت"
# ============================================================

from templates.template_base import BotTemplate


class BusinessCardTemplate(BotTemplate):
    key = "business_card"
    name = "ربات کارت ویزیت"
    description = "کارت ویزیت دیجیتال با لینک‌های اجتماعی، رزومه و تماس"
    icon = "🪪"
    version = "1.0.0"

    # Cheapest tier - mostly static content, low traffic
    plan_specs = [
        {"duration": "monthly",   "name": "ماهانه",   "price": 40_000,
         "max_bots": 1, "max_users_per_bot": 1_000,  "max_monthly_messages": 5_000},
        {"duration": "quarterly", "name": "سه ماهه",  "price": 110_000,
         "max_bots": 1, "max_users_per_bot": 3_000,  "max_monthly_messages": 15_000},
        {"duration": "biannual",  "name": "شش ماهه",  "price": 200_000,
         "max_bots": 2, "max_users_per_bot": 6_000,  "max_monthly_messages": 35_000},
        {"duration": "yearly",    "name": "سالانه",   "price": 360_000,
         "max_bots": 3, "max_users_per_bot": 15_000, "max_monthly_messages": 80_000},
    ]

    def get_pages(self):
        return {
            "home": {
                "text": "🪪 سلام!\nاینجا کارت ویزیت دیجیتال ماست.\n"
                        "از منوی زیر هر بخشی را که خواستید ببینید:",
                "buttons": [
                    {"text": "👤 درباره من", "type": "text_button",
                     "action": "open_page", "target": "about", "row": 0},
                    {"text": "💼 خدمات",     "type": "text_button",
                     "action": "open_page", "target": "services", "row": 0},
                    {"text": "📞 تماس",      "type": "text_button",
                     "action": "open_page", "target": "contact", "row": 1},
                    {"text": "🌐 شبکه‌های اجتماعی", "type": "text_button",
                     "action": "open_page", "target": "socials", "row": 1},
                    {"text": "📩 ارسال پیام", "type": "text_button",
                     "action": "run_flow", "target": "send_message", "row": 2},
                ],
            },
            "about": {
                "text": "👤 درباره من\n\nنام: -\nتخصص: -\nسابقه: -",
                "buttons": [{"text": "🔙 بازگشت", "type": "text_button",
                             "action": "open_page", "target": "home"}],
            },
            "services": {
                "text": "💼 خدمات\n\n• خدمت ۱\n• خدمت ۲\n• خدمت ۳",
                "buttons": [{"text": "🔙 بازگشت", "type": "text_button",
                             "action": "open_page", "target": "home"}],
            },
            "contact": {
                "text": "📞 تماس\n\nتلفن: -\nایمیل: -",
                "buttons": [{"text": "🔙 بازگشت", "type": "text_button",
                             "action": "open_page", "target": "home"}],
            },
            "socials": {
                "text": "🌐 ما را در شبکه‌های اجتماعی دنبال کنید:",
                "buttons": [
                    {"text": "اینستاگرام", "type": "url_button",
                     "action": "url", "target": "https://instagram.com/"},
                    {"text": "وب‌سایت",    "type": "url_button",
                     "action": "url", "target": "https://example.com"},
                    {"text": "🔙 بازگشت",  "type": "text_button",
                     "action": "open_page", "target": "home", "row": 1},
                ],
            },
        }

    def get_flows(self):
        return {
            "send_message": {
                "trigger": "📩 ارسال پیام",
                "steps": [
                    {"type": "send_message", "text": "📩 لطفاً پیام خود را برایم بنویسید."},
                    {"type": "ask_text", "var": "subject", "prompt": "موضوع پیام؟"},
                    {"type": "ask_text", "var": "body",    "prompt": "متن پیام؟"},
                    {"type": "ask_phone","var": "phone",   "prompt": "شماره تماس برای پاسخ؟"},
                    {"type": "send_message",
                     "text": "✅ پیام شما با موضوع «{subject}» دریافت شد.\n"
                             "در اولین فرصت پاسخ می‌دهیم."},
                    {"type": "finish"},
                ],
            }
        }


TEMPLATE = BusinessCardTemplate()
