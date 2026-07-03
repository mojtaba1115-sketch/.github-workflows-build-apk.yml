import flet as ft
import re

class GuaranteeApp:
    def __init__(self, page: ft.Page):
        self.page = page
        self.setup_page()
        
        # داده‌های ضرایب از فایل اکسل
        self.rate_table = {
            ("سپرده کوتاه مدت", "بسیار خوب-خوب"): 1.0,
            ("سپرده کوتاه مدت", "متوسط"): 1.2,
            ("سپرده کوتاه مدت", "ضعیف-بسیار ضعیف"): 1.3,
            ("چک", "بسیار خوب-خوب"): 2.0,
            ("چک", "متوسط"): 2.4,
            ("چک", "ضعیف-بسیار ضعیف"): 2.6,
            ("سپرده بلند مدت", "بسیار خوب-خوب"): 1.1,
            ("سپرده بلند مدت", "متوسط"): 1.32,
            ("سپرده بلند مدت", "ضعیف-بسیار ضعیف"): 1.43,
            ("ملک مسکونی", "بسیار خوب-خوب"): 1.5,
            ("ملک مسکونی", "متوسط"): 1.8,
            ("ملک مسکونی", "ضعیف-بسیار ضعیف"): 1.95,
        }
        
        self.build_ui()
    
    def setup_page(self):
        self.page.title = "سیستم محاسبه ضمانتنامه"
        self.page.scroll = None
        self.page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
        self.page.vertical_alignment = ft.MainAxisAlignment.CENTER
        self.page.bgcolor = ft.colors.GREY_50
        self.page.rtl = True
        self.page.window_width = 420
        self.page.window_height = 750
        self.page.window_resizable = False
    
    def format_number(self, value):
        """تبدیل عدد به فرمت سه رقم سه رقم با کاما"""
        try:
            if isinstance(value, str):
                value = value.replace(',', '')
            num = float(value)
            if num.is_integer():
                return f"{int(num):,}"
            else:
                return f"{num:,.2f}"
        except:
            return value
    
    def format_input_value(self, value):
        """فرمت کردن مقدار ورودی هنگام تایپ"""
        if not value:
            return ""
        cleaned = re.sub(r'[^\d.]', '', value)
        try:
            num = float(cleaned)
            if num.is_integer():
                return f"{int(num):,}"
            else:
                return f"{num:,.2f}"
        except:
            return cleaned
    
    def format_percent_input(self, value):
        """فرمت کردن درصد هنگام تایپ - فقط اعداد را نگه می‌دارد و % را اضافه می‌کند"""
        if not value:
            return ""
        cleaned = re.sub(r'[^\d.]', '', value)
        if cleaned:
            return f"{cleaned}%"
        return ""
    
    def build_ui(self):
        # عنوان اصلی
        title = ft.Text(
            "📋 محاسبه ضمانتنامه",
            size=22,
            weight=ft.FontWeight.BOLD,
            color=ft.colors.BLUE_700,
            text_align=ft.TextAlign.CENTER
        )
        
        subtitle = ft.Text(
            "سپرده نقدی، کارمزد و مبلغ وثیقه",
            size=11,
            color=ft.colors.GREY_600,
            text_align=ft.TextAlign.CENTER
        )
        
        # انتخاب نوع وثیقه
        self.collateral_type = ft.Dropdown(
            label="نوع وثیقه",
            hint_text="انتخاب کنید",
            width=320,
            options=[
                ft.dropdown.Option("سپرده کوتاه مدت", "سپرده کوتاه مدت"),
                ft.dropdown.Option("سپرده بلند مدت", "سپرده بلند مدت"),
                ft.dropdown.Option("چک", "چک"),
                ft.dropdown.Option("ملک مسکونی", "ملک مسکونی"),
            ],
            value="سپرده کوتاه مدت",
            bgcolor=ft.colors.WHITE,
            border_radius=8,
            height=45,
            text_size=13,
        )
        
        # انتخاب رتبه اعتباری
        self.credit_rating = ft.Dropdown(
            label="رتبه اعتباری",
            hint_text="انتخاب کنید",
            width=320,
            options=[
                ft.dropdown.Option("بسیار خوب-خوب", "بسیار خوب-خوب"),
                ft.dropdown.Option("متوسط", "متوسط"),
                ft.dropdown.Option("ضعیف-بسیار ضعیف", "ضعیف-بسیار ضعیف"),
            ],
            value="بسیار خوب-خوب",
            bgcolor=ft.colors.WHITE,
            border_radius=8,
            height=45,
            text_size=13,
        )
        
        # مبلغ ضمان
        self.guarantee_amount = ft.TextField(
            label="مبلغ ضمان (ریال)",
            hint_text="مثال: 2,000,000,000",
            width=320,
            keyboard_type=ft.KeyboardType.NUMBER,
            text_align=ft.TextAlign.CENTER,
            bgcolor=ft.colors.WHITE,
            border_radius=8,
            content_padding=8,
            text_size=13,
            value="2,000,000,000",
            height=45,
            on_change=self.format_guarantee_amount,
        )
        
        # درصد وجه نقد - بصورت درصد
        self.cash_percent = ft.TextField(
            label="درصد وجه نقد",
            hint_text="مثال: 10",
            width=320,
            keyboard_type=ft.KeyboardType.NUMBER,
            text_align=ft.TextAlign.CENTER,
            bgcolor=ft.colors.WHITE,
            border_radius=8,
            content_padding=8,
            text_size=13,
            value="10%",
            height=45,
            on_change=self.format_cash_percent,
        )
        
        # مدت (روز)
        self.duration = ft.TextField(
            label="مدت (روز)",
            hint_text="مثال: 90",
            width=320,
            keyboard_type=ft.KeyboardType.NUMBER,
            text_align=ft.TextAlign.CENTER,
            bgcolor=ft.colors.WHITE,
            border_radius=8,
            content_padding=8,
            text_size=13,
            value="90",
            height=45,
        )
        
        # دکمه محاسبه
        calculate_btn = ft.ElevatedButton(
            "🧮 محاسبه",
            on_click=self.calculate,
            width=320,
            height=40,
            bgcolor=ft.colors.BLUE_700,
            color=ft.colors.WHITE,
            style=ft.ButtonStyle(
                shape=ft.RoundedRectangleBorder(radius=10),
            ),
        )
        
        # دکمه پاک کردن
        clear_btn = ft.OutlinedButton(
            "🗑️ پاک کردن",
            on_click=self.clear_fields,
            width=320,
            height=37,
            style=ft.ButtonStyle(
                shape=ft.RoundedRectangleBorder(radius=10),
            ),
        )
        
        # ایجاد نتیجه با ارجاع به متغیرها
        self.result_title = ft.Text(
            "نتایج محاسبه",
            size=15,
            weight=ft.FontWeight.BOLD,
            color=ft.colors.BLUE_700,
        )
        
        self.result_rows = [
            self.create_result_row("💰 سپرده نقدی:", "0"),
            self.create_result_row("💳 کارمزد:", "0"),
            self.create_result_row("🏦 مبلغ وثیقه:", "0")
        ]
        
        # نتیجه
        self.result_container = ft.Container(
            content=ft.Column([
                self.result_title,
                ft.Divider(height=5),
                *self.result_rows,
            ], spacing=8),
            padding=12,
            bgcolor=ft.colors.GREEN_50,
            border_radius=10,
            width=320,
            visible=False
        )
        
        # اضافه کردن به صفحه با فاصله یکسان
        self.page.add(
            ft.Container(
                content=ft.Column([
                    title,
                    subtitle,
                    ft.Divider(height=10, color=ft.colors.TRANSPARENT),
                    self.collateral_type,
                    ft.Divider(height=8, color=ft.colors.TRANSPARENT),
                    self.credit_rating,
                    ft.Divider(height=8, color=ft.colors.TRANSPARENT),
                    self.guarantee_amount,
                    ft.Divider(height=8, color=ft.colors.TRANSPARENT),
                    self.cash_percent,
                    ft.Divider(height=8, color=ft.colors.TRANSPARENT),
                    self.duration,
                    ft.Divider(height=12, color=ft.colors.TRANSPARENT),
                    calculate_btn,
                    ft.Divider(height=5, color=ft.colors.TRANSPARENT),
                    clear_btn,
                    ft.Divider(height=12, color=ft.colors.TRANSPARENT),
                    self.result_container,
                ], spacing=0, horizontal_alignment=ft.CrossAxisAlignment.CENTER),
                padding=18,
                bgcolor=ft.colors.WHITE,
                border_radius=12,
                width=360,
                shadow=ft.BoxShadow(
                    spread_radius=1,
                    blur_radius=8,
                    color=ft.colors.GREY_300,
                )
            )
        )
    
    def format_guarantee_amount(self, e):
        """فرمت کردن مبلغ ضمان هنگام تایپ"""
        if self.guarantee_amount.value:
            formatted = self.format_input_value(self.guarantee_amount.value)
            self.guarantee_amount.value = formatted
            self.page.update()
    
    def format_cash_percent(self, e):
        """فرمت کردن درصد وجه نقد هنگام تایپ"""
        if self.cash_percent.value:
            formatted = self.format_percent_input(self.cash_percent.value)
            self.cash_percent.value = formatted
            self.page.update()
    
    def create_result_row(self, label, value):
        return ft.Row([
            ft.Text(label, size=13, weight=ft.FontWeight.W_500, color=ft.colors.GREY_700),
            ft.Text(value, size=13, weight=ft.FontWeight.BOLD, color=ft.colors.GREEN_700)
        ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN)
    
    def get_rate(self, collateral_type, credit_rating):
        key = (collateral_type, credit_rating)
        return self.rate_table.get(key, 1.0)
    
    def calculate_commission(self, collateral_type, guarantee_amount, cash_percent, duration):
        """
        محاسبه کارمزد بر اساس فرمول اکسل:
        کارمزد = مبلغ ضمان * (1 - درصد وجه نقد) * نرخ کارمزد * (مدت + 1) / 365
        
        برای سپرده کوتاه مدت و بلند مدت:
        اگر کارمزد < 650,000 باشد، کارمزد = 650,000
        """
        # مبلغ پایه برای محاسبه کارمزد
        base_amount = guarantee_amount * (1 - cash_percent)
        
        if collateral_type in ["سپرده کوتاه مدت", "سپرده بلند مدت"]:
            # نرخ 0.5 درصد
            commission = base_amount * 0.5 / 100 * (duration + 1) / 365
            # حداقل کارمزد 650,000 ریال
            if commission < 650000:
                commission = 650000
        elif collateral_type == "چک":
            # نرخ 2.25 درصد
            commission = base_amount * 2.25 / 100 * (duration + 1) / 365
        elif collateral_type == "ملک مسکونی":
            # نرخ 1 درصد
            commission = base_amount * 1 / 100 * (duration + 1) / 365
        else:
            commission = 0
            
        return commission
    
    def calculate(self, e):
        try:
            # دریافت مقادیر
            guarantee_amount_str = self.guarantee_amount.value.replace(',', '') if self.guarantee_amount.value else "0"
            guarantee_amount = float(guarantee_amount_str or 0)
            
            # دریافت درصد وجه نقد - حذف علامت % و تبدیل به عدد
            cash_percent_str = self.cash_percent.value.replace('%', '').replace(',', '') if self.cash_percent.value else "0"
            cash_percent = float(cash_percent_str or 0) / 100  # تبدیل به عدد اعشاری
            
            duration = float(self.duration.value or 0)
            collateral_type = self.collateral_type.value
            credit_rating = self.credit_rating.value
            
            # اعتبارسنجی
            if guarantee_amount <= 0:
                self.show_error("مبلغ ضمان باید بزرگتر از صفر باشد")
                return
            
            if cash_percent < 0 or cash_percent > 1:
                self.show_error("درصد وجه نقد باید بین 0 تا 100 باشد")
                return
            
            if duration <= 0:
                self.show_error("مدت باید بزرگتر از صفر باشد")
                return
            
            # دریافت ضریب بر اساس نوع وثیقه و رتبه اعتباری
            rate = self.get_rate(collateral_type, credit_rating)
            
            # محاسبه سپرده نقدی
            cash_deposit = guarantee_amount * cash_percent
            
            # محاسبه کارمزد
            commission = self.calculate_commission(
                collateral_type, 
                guarantee_amount, 
                cash_percent, 
                duration
            )
            
            # محاسبه مبلغ وثیقه
            # مبلغ وثیقه = مبلغ ضمان * (1 - درصد وجه نقد) * ضریب
            collateral_amount = guarantee_amount * (1 - cash_percent) * rate
            
            # بروزرسانی نتایج با فرمت سه رقم سه رقم
            result_values = [
                f"{cash_deposit:,.0f}",
                f"{commission:,.0f}",
                f"{collateral_amount:,.0f}"
            ]
            
            for i, row in enumerate(self.result_rows):
                row.controls[1].value = result_values[i]
                row.controls[1].color = ft.colors.GREEN_700
            
            # نمایش نتایج
            self.result_container.visible = True
            self.result_container.bgcolor = ft.colors.GREEN_50
            self.result_title.value = "✅ نتایج محاسبه"
            self.result_title.color = ft.colors.BLUE_700
            
            self.page.update()
            
        except ValueError:
            self.show_error("لطفاً اعداد معتبر وارد کنید")
        except Exception as ex:
            self.show_error(f"خطا در محاسبه: {str(ex)}")
    
    def show_error(self, message):
        self.result_container.visible = True
        self.result_container.bgcolor = ft.colors.RED_50
        self.result_title.value = f"⚠️ {message}"
        self.result_title.color = ft.colors.RED_700
        
        # فقط ۳ ردیف اول را بروزرسانی می‌کنیم
        for i in range(min(3, len(self.result_rows))):
            self.result_rows[i].controls[1].value = "❌"
            self.result_rows[i].controls[1].color = ft.colors.RED_700
        
        self.page.update()
    
    def clear_fields(self, e):
        self.guarantee_amount.value = "2,000,000,000"
        self.cash_percent.value = "10%"
        self.duration.value = "90"
        self.collateral_type.value = "سپرده کوتاه مدت"
        self.credit_rating.value = "بسیار خوب-خوب"
        
        self.result_container.visible = False
        self.result_container.bgcolor = ft.colors.GREEN_50
        self.result_title.value = "نتایج محاسبه"
        self.result_title.color = ft.colors.BLUE_700
        
        self.page.update()

def main(page: ft.Page):
    app = GuaranteeApp(page)

if __name__ == "__main__":
    ft.app(target=main)