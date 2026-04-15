# 🟩 إعداد ChatGPT Custom GPT

## المتطلبات
- حساب OpenAI
- اشتراك **ChatGPT Plus** لإنشاء الـ GPT
- المستخدمون بـ Free يمكنهم الاستخدام عبر الرابط المشترك (مع قيود)

---

## الإعداد خطوة بخطوة

### ١. افتح GPT Builder
اذهب إلى [chatgpt.com](https://chatgpt.com)  
القائمة الجانبية ← **Explore GPTs** ← **+ Create**  
اختار تبويب **Configure** مباشرةً

### ٢. أدخل البيانات الأساسية

**Name:**
```
مرشد الأدوية النفسية
```

**Description:**
```
مساعد متخصص يشرح الأدوية النفسية وأعراضها الجانبية، ويبني معك خطة علمية مقترحة تأخذها لطبيبك — بالعربية الدافئة
```

### ٣. أضف الـ Instructions
- انسخ محتوى [`system_prompt.md`](system_prompt.md) كاملاً
- الصقه في خانة **Instructions**

### ٤. ارفع الـ Knowledge Files

في خانة **Knowledge** ← **Upload files**:

| الترتيب | الملف |
|---------|-------|
| 1 | `PSYCHIATRIC_MEDICATION_COUNSELOR_v2.txt` |
| 2 | `MERGED_01_stahl_neuroscience.pdf` |
| 3 | `MERGED_02_stahl_depression_anxiety.pdf` |
| 4 | `MERGED_03_stahl_psychosis.pdf` |
| 5 | `MERGED_04_maudsley_mood_anxiety.pdf` |
| 6 | `MERGED_05_maudsley_pharmacology.pdf` |

### ٥. أضف Conversation Starters

في خانة **Conversation starters** أضف هذه الأسطر الأربعة:

```
عندي قلق من دواء بدأت آخده، ممكن تشرحلي؟
عاوز أوقف دوائي، إيه الطريقة الصح؟
بحس بأعراض جانبية من الدواء، هل ده طبيعي؟
اشرحلي دواء اسمه...
```

### ٦. إعدادات الـ Capabilities

| الميزة | الإعداد |
|--------|---------|
| Web Search | ✅ فعّل |
| DALL·E Image Generation | ❌ أوقف |
| Code Interpreter | اختياري |

### ٧. إعدادات المشاركة

في **Additional Settings**:
- اختار **Anyone with the link** — لأي حد يقدر يصل للرابط

### ٨. نشر الـ GPT
- اضغط **Save** ← **Confirm**
- انسخ الرابط وشاركه ✅

---

## اختبر الـ GPT

جرب هذه الأسئلة:

```
بقالي 6 شهور على ريفوتريل 0.5mg كل يوم وعاوز أوقفه تدريجياً
```

```
بدأت سيبرالكس من أسبوع وبحس بغثيان — ده هيعدي؟
```

---

## مشاركة الـ GPT

بعد النشر، الرابط يبقى متاح لأي حد:
- مستخدمو **Plus**: يستخدمون بدون قيود
- مستخدمو **Free**: يستخدمون بحد أقصى عدد محادثات يومياً

---

## استكشاف الأخطاء

| المشكلة | الحل |
|---------|------|
| الـ GPT مش بيبحث في الملفات | تأكد من تفعيل Code Interpreter في Capabilities |
| بيجاوب بدون خطة مقترحة | تأكد من نسخ الـ prompt كامل |
| الملف مش بيرفع | تأكد من أن حجمه أقل من 512MB |
