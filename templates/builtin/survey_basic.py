# ============================================================
# templates/builtin/survey_basic.py
# ============================================================
# 📋 Template "ربات نظرسنجی"
# ============================================================

from templates.template_base import BotTemplate


class SurveyTemplate(BotTemplate):
    key = "survey_basic"
    name = "ربات نظرسنجی"
    description = "جمع‌آوری نظر کاربران با چند سوال متنی/عددی"
    icon = "📋"
    version = "1.0.0"

    # Survey bots are cheaper; small message footprint.
    plan_specs = [
        {"duration": "monthly",   "name": "ماهانه",   "price": 80_000,
         "max_bots": 1, "max_users_per_bot": 2_000,  "max_monthly_messages": 10_000},
        {"duration": "quarterly", "name": "سه ماهه",  "price": 210_000,
         "max_bots": 1, "max_users_per_bot": 5_000,  "max_monthly_messages": 30_000},
        {"duration": "biannual",  "name": "شش ماهه",  "price": 400_000,
         "max_bots": 2, "max_users_per_bot": 10_000, "max_monthly_messages": 70_000},
        {"duration": "yearly",    "name": "سالانه",   "price": 720_000,
         "max_bots": 3, "max_users_per_bot": 20_000, "max_monthly_messages": 150_000},
    ]

    def get_pages(self):
        return {
            "home": {
                "text": "📋 ربات نظرسنجی\n\nدر این نظرسنجی کوتاه شرکت کنید:",
                "buttons": [
                    {"text": "✏️ شروع نظرسنجی", "type": "text_button",
                     "action": "run_flow", "target": "survey", "row": 0},
                    {"text": "📊 درباره نظرسنجی", "type": "text_button",
                     "action": "open_page", "target": "about", "row": 1},
                ],
            },
            "about": {
                "text": "📊 درباره این نظرسنجی\n\n"
                        "هدف ما شناخت بهتر شماست.\n"
                        "اطلاعات شما کاملاً محرمانه نگه‌داری می‌شود.",
                "buttons": [
                    {"text": "🔙 بازگشت", "type": "text_button",
                     "action": "open_page", "target": "home"},
                    {"text": "✏️ شروع نظرسنجی", "type": "text_button",
                     "action": "run_flow", "target": "survey"},
                ],
            },
            "done": {
                "text": "✅ ممنون از شرکت شما در نظرسنجی!",
                "buttons": [
                    {"text": "🏠 بازگشت", "type": "text_button",
                     "action": "open_page", "target": "home"},
                ],
            },
        }

    def get_flows(self):
        return {
            "survey": {
                "trigger": "✏️ شروع نظرسنجی",
                "steps": [
                    {"type": "send_message", "text": "✏️ نظرسنجی - فقط ۴ سوال کوتاه:"},
                    {"type": "ask_text",   "var": "name",       "prompt": "۱) نام شما؟"},
                    {"type": "ask_number", "var": "age",        "prompt": "۲) سن شما؟"},
                    {"type": "ask_text",   "var": "feedback",   "prompt": "۳) نظرتان درباره خدمات؟"},
                    {"type": "ask_number", "var": "rating",     "prompt": "۴) امتیاز شما از ۱ تا ۵؟"},
                    {"type": "send_message",
                     "text": "✅ {name} عزیز، پاسخ‌های شما ثبت شد.\n"
                             "امتیاز شما: {rating}/5\n"
                             "نظر: {feedback}"},
                    {"type": "finish"},
                ],
            }
        }


TEMPLATE = SurveyTemplate()
