import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
import sympy as sp
import re
import random

# =========================
# 🎨 تنظیمات گرافیکی و استایل یکپارچه (کنتراست بالا)
# =========================
st.set_page_config(page_title="Hessaban Smart Assistant", layout="wide", page_icon="🎓")

st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Vazirmatn:wght@400;700&display=swap');
    * { font-family: 'Vazirmatn', sans-serif; direction: rtl; }
    
    .stApp { background-color: #ffffff; }

    /* کادر هوشمند برای تمام متون (مشکی خالص روی زرد آموزشی) */
    .smart-text-box {
        background-color: #fffde7; 
        border: 2px solid #fde047;
        border-right: 12px solid #eab308;
        padding: 25px;
        border-radius: 15px;
        color: #000000 !important; 
        font-size: 20px;
        font-weight: bold;
        line-height: 1.8;
        margin-bottom: 20px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.05);
    }

    /* کادر سبز برای حل تشریحی */
    .solution-card {
        background-color: #f0fdf4;
        border-right: 12px solid #22c55e;
        padding: 25px;
        border-radius: 15px;
        color: #166534;
        font-size: 19px;
        line-height: 1.8;
    }

    /* دکمه‌های منو افقی (مطابق عکس کاربر) */
    .stButton>button {
        border-radius: 16px;
        height: 5.5em;
        font-size: 18px;
        font-weight: 700;
        background-color: #f8fafc;
        border: 2px solid #3b82f6;
        transition: 0.3s ease;
        color: #000000;
    }
    .stButton>button:hover {
        background-color: #3b82f6;
        color: white;
        transform: translateY(-3px);
    }
    </style>
    """, unsafe_allow_html=True)

# مدیریت وضعیت برنامه (Session State)
if 'mistakes' not in st.session_state: st.session_state.mistakes = 0
if 'current_q' not in st.session_state: st.session_state.current_q = None
if 'menu' not in st.session_state: st.session_state.menu = "🏠 خانه"

# =========================
# 🧭 منوبار افقی (Horizontal Navigation)
# =========================
m1, m2, m3, m4 = st.columns(4)
with m1:
    if st.button("🏠\nصفحه اصلی"): st.session_state.menu = "🏠 خانه"
with m2:
    if st.button("📈\nرسم نمودار"): st.session_state.menu = "📈 رسم نمودار"
with m3:
    if st.button("🎯\nتمرین هوشمند"): st.session_state.menu = "🎯 تمرین"
with m4:
    if st.button("🔢\nحل معادلات"): st.session_state.menu = "🔢 حل معادلات"

st.divider()

# =========================
# 🛠 موتور محاسباتی ریاضی
# =========================
def process_math(expr):
    expr = expr.lower().replace(" ", "").replace("^", "**")
    expr = re.sub(r"(\d)([a-z\(])", r"\1*\2", expr)
    expr = re.sub(r"([\)x])(\d)", r"\1*\2", expr)
    if "log" in expr and "np.log" not in expr:
        expr = expr.replace("log", "np.log10")
    return expr

# =========================
# 🏠 محتوای صفحه اصلی
# =========================
if st.session_state.menu == "🏠 خانه":
    st.markdown("""
        <div class="smart-text-box">
            💎 به دستیار هوشمند حسابان ۱۱ خوش آمدید!<br>
            این برنامه بر اساس آخرین استانداردهای آموزشی برای یادگیری فصول ۴ و ۵ طراحی شده است.<br><br>
            🚀 قابلیت‌های کلیدی:<br>
            • رسم و تحلیل توابع مثلثاتی و لگاریتمی (با تشخیص خودکار دامنه)<br>
            • حل‌کننده انواع معادلات رادیکالی، لگاریتمی و درجه دوم<br>
            • بانک سوالات هوشمند با سیستم "۳ اشتباه و حل تشریحی"
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("""
        <div class="smart-text-box" style="background-color: #f0f9ff; border-right-color: #0ea5e9;">
            📌 سرفصل‌های تحت پوشش:<br>
            - مفاهیم رادیان و کمان (فصل ۴)<br>
            - رسم سینوس و کسینوس و انتقال آن‌ها<br>
            - ویژگی‌های لگاریتم و رشد/زوال (فصل ۵)
        </div>
        """, unsafe_allow_html=True)

# =========================
# 📈 رسم نمودار (مثلثاتی و لگاریتمی)
# =========================
elif st.session_state.menu == "📈 رسم نمودار":
    st.markdown('<div class="smart-text-box">📉 راهنما: ضابطه را وارد کنید (مثلاً log(x) یا 2*cos(x)). برنامه نمودار را رسم و تحلیل می‌کند.</div>', unsafe_allow_html=True)
    u_input = st.text_input("ضابطه تابع را اینجا بنویسید:", "sin(x)")
    
    if st.button("🎨 رسم نمودار حرفه‌ای"):
        try:
            expr = process_math(u_input).replace("sin", "np.sin").replace("cos", "np.cos")
            is_log = "log" in u_input
            # تنظیم خودکار بازه برای لگاریتم (فقط اعداد مثبت)
            x = np.linspace(0.01, 10, 1000) if is_log else np.linspace(-2*np.pi, 2*np.pi, 1000)
            y = eval(expr, {"np": np, "x": x})

            fig, ax = plt.subplots(figsize=(10, 4))
            ax.plot(x, y, color='#2563eb', lw=3)
            ax.axhline(0, color='black', lw=1); ax.axvline(0, color='black', lw=1)
            ax.grid(True, linestyle='--', alpha=0.5)
            st.pyplot(fig)
            
            st.markdown(f'<div class="smart-text-box">✅ تحلیل ریاضی نمودار:<br>بیشترین مقدار (Max): {np.max(y):.2f}<br>کمترین مقدار (Min): {np.min(y):.2f}</div>', unsafe_allow_html=True)
        except:
            st.error("خطا در ورود ضابطه! لطفاً از ضرب (*) بین اعداد و متغیرها استفاده کنید.")

# =========================
# 🎯 تمرین هوشمند (۳ اشتباه و حل تشریحی)
# =========================
elif st.session_state.menu == "🎯 تمرین":
    if st.button("🔄 دریافت سوال جدید") or st.session_state.current_q is None:
        qs = [
            {"q": "در یک دایره به شعاع ۱۰، طول کمان روبه‌رو به زاویه مرکزی ۹۰ درجه چقدر است؟ (pi=3.14)", "ans": "15.7", "step": "۱. تبدیل زاویه به رادیان: 90 * (3.14/180) = 1.57 rad<br>۲. استفاده از فرمول L = r * θ<br>۳. محاسبه: 10 * 1.57 = 15.7"},
            {"q": "حاصل عبارت cos(150) + sin(120) را به دست آورید.", "ans": "0", "step": "۱. cos(150) = -cos(30) = -√3/2<br>۲. sin(120) = sin(60) = √3/2<br>۳. مجموع این دو مقدار برابر با صفر است."},
            {"q": "در معادله log(x) = 2 مقدار x کدام است؟", "ans": "100", "step": "چون مبنای لگاریتم نوشته نشده، مبنا ۱۰ است.<br>طبق تعریف لگاریتم: 10 به توان 2 برابر x است.<br>x = 100"}
        ]
        st.session_state.current_q = random.choice(qs)
        st.session_state.mistakes = 0
        st.rerun()

    q = st.session_state.current_q
    st.markdown(f'<div class="smart-text-box">❓ سوال:<br>{q["q"]}</div>', unsafe_allow_html=True)

    if st.session_state.mistakes < 3:
        ans_in = st.text_input(f"پاسخ (تلاش‌های باقی‌مانده: {3 - st.session_state.mistakes}):")
        if st.button("✔️ بررسی پاسخ"):
            if ans_in.strip() == q["ans"]:
                st.success("✅ آفرین! پاسخ کاملاً درست بود.")
            else:
                st.session_state.mistakes += 1
                st.rerun()
    else:
        st.error("🚫 متأسفانه ۳ بار اشتباه کردید. پاسخ قفل شد.")
        st.markdown(f'<div class="solution-card"><b>📖 راه حل تشریحی گام‌به‌گام:</b><br>{q["step"]}</div>', unsafe_allow_html=True)
        st.info(f"✅ پاسخ نهایی: {q['ans']}")

# =========================
# 🔢 حل معادلات
# =========================
elif st.session_state.menu == "🔢 حل معادلات":
    st.markdown('<div class="smart-text-box">📟 راهنما: معادله را وارد کنید (مثلاً x**2 - 5*x + 6 = 0). برنامه ریشه‌های دقیق را محاسبه می‌کند.</div>', unsafe_allow_html=True)
    eq = st.text_input("معادله حسابان:")
    if st.button("🔍 حل کن"):
        try:
            x = sp.Symbol('x')
            f_eq = process_math(eq).replace("=", "-(") + ")" if "=" in eq else process_math(eq)
            sols = sp.solve(sp.sympify(f_eq), x)
            st.markdown(f'<div class="smart-text-box">✅ جواب‌های معادله:<br>{sols}</div>', unsafe_allow_html=True)
        except:
            st.error("ساختار معادله اشتباه است! برای توان از ** استفاده کنید.")