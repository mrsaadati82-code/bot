# ============================================================
# templates/builtin/support_ticket.py
# ============================================================
# 🎫 Template "ربات تیکت پشتیبانی"
# ============================================================

from templates.template_base import BotTemplate


class SupportTicketTemplate(BotTemplate):
    key = "support_ticket"
    name = "ربات تیکت پشتیبانی"
    description = "دریافت تیکت پشتیبانی با اولویت‌بندی، دسته‌بندی و پیگیری"
    icon = "🎫"
    version = "1.0.0"

    # Heavy plan tier - support bots need broad limits
    plan_specs = [
        {"duration": "monthly",   "name": "ماهانه",   "price": 250_000,
         "max_bots": 1, "max_users_per_bot": 8_000,  "max_monthly_messages": 50_000},
        {"duration": "quarterly", "name": "سه ماهه",  "price": 680_000,
         "max_bots": 2, "max_users_per_bot": 20_000, "max_monthly_messages": 150_000},
        {"duration": "biannual",  "name": "شش ماهه",  "price": 1_280_000,
         "max_bots": 3, "max_users_per_bot": 40_000, "max_monthly_messages": 350_000},
        {"duration": "yearly",    "name": "سالانه",   "price": 2_300_000,
         "max_bots": 5, "max_users_per_bot": 100_000, "max_monthly_messages": 800_000},
    ]

    def get_pages(self):
        return {
            "home": {
                "text": "🎫 سامانه پشتیبانی\n\nچطور می‌توانیم کمکتان کنیم؟",
                "buttons": [
                    {"text": "📝 ثبت تیکت جدید", "type": "text_button",
                     "action": "run_flow", "target": "new_ticket", "row": 0},
                    {"text": "📂 تیکت‌های من",   "type": "text_button",
                     "action": "open_page", "target": "my_tickets", "row": 0},
                    {"text": "📚 سوالات متداول", "type": "text_button",
                     "action": "open_page", "target": "faq", "row": 1},
                    {"text": "ℹ️ ساعات کاری",  "type": "text_button",
                     "action": "open_page", "target": "hours", "row": 1},
                ],
            },
            "faq": {
                "text": "📚 سوالات متداول\n\n"
                        "❓ چگونه تیکت ثبت کنم؟\n"
                        "روی «📝 ثبت تیکت جدید» بزنید و مراحل را دنبال کنید.\n\n"
                        "❓ مدت پاسخ‌گویی چقدر است؟\n"
                        "حداکثر ۲۴ ساعت کاری.",
                "buttons": [{"text": "🔙 بازگشت", "type": "text_button",
                             "action": "open_page", "target": "home"}],
            },
            "my_tickets": {
                "text": "📂 تیکت‌های شما\n\n"
                        "این بخش در نسخه‌های بعدی فعال می‌شود.\n"
                        "فعلاً تیکت‌های شما برای ادمین ارسال می‌گردد.",
                "buttons": [{"text": "🔙 بازگشت", "type": "text_button",
                             "action": "open_page", "target": "home"}],
            },
            "hours": {
                "text": "ℹ️ ساعات کاری\n\nشنبه تا چهارشنبه: ۹ صبح تا ۶ عصر\nپنج‌شنبه: ۹ تا ۱",
                "buttons": [{"text": "🔙 بازگشت", "type": "text_button",
                             "action": "open_page", "target": "home"}],
            },
        }

    def get_flows(self):
        return {
            "new_ticket": {
                "trigger": "📝 ثبت تیکت جدید",
                "steps": [
                    {"type": "send_message", "text": "📝 ثبت تیکت جدید"},
                    {"type": "ask_text",   "var": "subject",  "prompt": "موضوع تیکت؟"},
                    {"type": "ask_text",   "var": "category", "prompt": "دسته‌بندی؟ (فنی / مالی / عمومی)"},
                    {"type": "ask_number", "var": "priority", "prompt": "اولویت ۱ (کم) تا ۵ (فوری)؟"},
                    {"type": "ask_text",   "var": "details",  "prompt": "شرح کامل مشکل؟"},
                    {"type": "ask_phone",  "var": "phone",    "prompt": "شماره تماس برای پیگیری؟"},
                    {"type": "condition",
                     "if": {"var": "priority", "op": ">=", "value": 4},
                     "then": 7, "else": 8},
                    {"type": "send_message",
                     "text": "🚨 تیکت اضطراری شما با موضوع «{subject}» ثبت شد.\n"
                             "تیم پشتیبانی به‌سرعت تماس می‌گیرد."},
                    {"type": "send_message",
                     "text": "✅ تیکت شما با موضوع «{subject}» در دسته «{category}» ثبت شد.\n"
                             "حداکثر ۲۴ ساعت آینده پاسخ می‌دهیم."},
                    {"type": "finish"},
                ],
            }
        }


TEMPLATE = SupportTicketTemplate()
