import streamlit as st
import google.generativeai as genai
from PIL import Image
import io

# إعداد الصفحة
st.set_page_config(page_title="AI File Creator", layout="centered")
st.title("🤖 المساعد الذكي: تحليل صور وإنشاء ملفات")

# الحصول على الـ API Key من إعدادات السيرفر السحابي
if "GEMINI_API_KEY" in st.secrets:
    genai.configure(api_key=st.secrets["GEMINI_API_KEY"])
else:
    st.error("رجاءً قم بإضافة GEMINI_API_KEY في الـ Secrets")

model = genai.GenerativeModel('gemini-1.5-flash')

# رفع الصورة
uploaded_file = st.file_uploader("ارفع صورة (لو عاوز تحللها)", type=['png', 'jpg', 'jpeg'])

# خانة الطلب
user_input = st.text_area("ماذا تريد مني؟ (مثلاً: استخرج النص في ملف txt، أو حول الجدول لملف Excel)")

if st.button("تنفيذ وإرسال الملف"):
    if user_input:
        with st.spinner("جاري المعالجة..."):
            # لو فيه صورة، نبعتها مع الكلام، لو مفيش نبعت كلام بس
            content = [user_input, Image.open(uploaded_file)] if uploaded_file else [user_input]
            response = model.generate_content(content)
            
            st.subheader("الرد:")
            st.write(response.text)
            
            # منطق إنشاء ملف نصي تلقائي لأي رد
            buffer = io.BytesIO()
            buffer.write(response.text.encode())
            buffer.seek(0)
            
            st.download_button(
                label="📥 تحميل الرد كملف نصي (.txt)",
                data=buffer,
                file_name="ai_output.txt",
                mime="text/plain"
            )
    else:
        st.warning("اكتب طلباً أولاً!")
