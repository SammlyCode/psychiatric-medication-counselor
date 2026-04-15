<div align="center">

# 🧠 مرشد الأدوية النفسية
### Psychiatric Medication Counselor

**مساعد ذكي متخصص يشرح الأدوية النفسية ويبني معك خطة علمية مقترحة لطبيبك**

[![Gemini](https://img.shields.io/badge/Gemini%20Gem-Ready-4285F4?style=flat-square&logo=google)](gemini/)
[![ChatGPT](https://img.shields.io/badge/ChatGPT%20GPT-Ready-10a37f?style=flat-square&logo=openai)](chatgpt/)
[![License](https://img.shields.io/badge/License-MIT-2d5248?style=flat-square)](LICENSE)
[![by Sammly](https://img.shields.io/badge/by-Sammly-c8773a?style=flat-square)](https://sammly.com)

[🚀 ابدأ فوراً](#-ابدأ-فوراً) · [Gemini](#-gemini-gem) · [ChatGPT](#-chatgpt-gpt) · [الـ Knowledge](#-قاعدة-المعرفة) · [المساهمة](#-كيف-تساهم)

</div>

---

## 🎯 ما هو هذا المشروع؟

مرشد ذكي مبني على أحدث نماذج الذكاء الاصطناعي، مصمم للمرضى الذين يشعرون بالقلق تجاه أدويتهم النفسية.

**لا يكتفي بالشرح** — بل يسألك عن جرعتك ومدة استخدامك، ثم يبني لك خطة علمية مقترحة مستندة إلى Maudsley وStahl، تأخذها لطبيبك ليوافق عليها.

### ✅ يفعل
- يسأل عن تفاصيل حالتك قبل أن يجيب
- يشرح آليات الأدوية بتشبيهات عربية مفهومة
- يتعرف على الأسماء التجارية المصرية والعربية
- يبني خطة تخفيض تدريجية علمية مقترحة
- يحيل فوراً للطوارئ عند أي علامة خطر

### ❌ لا يفعل
- لا يصف أدوية أو يعدّل جرعات
- لا يُشخّص أي حالة نفسية
- لا يستبدل الطبيب المعالج
- لا يضمن نتائج علاجية

---

## 🚀 ابدأ فوراً

اختر المنصة التي تستخدمها:

| المنصة | الاشتراك المطلوب | الجودة |
|--------|-----------------|--------|
| [Gemini Gem](gemini/) | Gemini Advanced | ⭐⭐⭐⭐⭐ أعلى جودة |
| [ChatGPT GPT](chatgpt/) | ChatGPT Plus أو Free (محدود) | ⭐⭐⭐⭐⭐ جودة عالية |

> **لا تعرف أي منصة تختار؟** ابدأ بـ ChatGPT — أسهل في الإعداد وأسرع في الوصول.

---

## 🟦 Gemini Gem

### المتطلبات
- حساب Google
- اشتراك **Gemini Advanced** (مدفوع)

### الإعداد — 5 دقائق

**الخطوة ١:** افتح [gemini.google.com](https://gemini.google.com) ← Gems ← **+ New Gem**

**الخطوة ٢:** في خانة **Instructions** — انسخ والصق محتوى:
```
gemini/system_prompt.md
```

**الخطوة ٣:** في خانة **Knowledge** — ارفع هذه الملفات بالترتيب:
```
knowledge/PSYCHIATRIC_MEDICATION_COUNSELOR_v2.txt   ← أولاً دائماً
knowledge/MERGED_01_stahl_neuroscience.pdf
knowledge/MERGED_02_stahl_depression_anxiety.pdf
knowledge/MERGED_03_stahl_psychosis.pdf
knowledge/MERGED_04_maudsley_mood_anxiety.pdf
knowledge/MERGED_05_maudsley_pharmacology.pdf
```

> **ملاحظة:** ملفات الـ PDF ليست مرفقة في هذا الـ repo لأسباب حقوق الملكية الفكرية.  
> راجع [قسم الـ Knowledge](#-قاعدة-المعرفة) لمعرفة كيف تحصل عليها.

**الخطوة ٤:** اضغط **Save** — الـ Gem جاهز ✅

---

## 🟩 ChatGPT GPT

### المتطلبات
- حساب OpenAI
- اشتراك **ChatGPT Plus** للإنشاء (الاستخدام ممكن بـ Free مع قيود)

### الإعداد — 5 دقائق

**الخطوة ١:** افتح [chatgpt.com](https://chatgpt.com) ← Explore GPTs ← **+ Create** ← تبويب **Configure**

**الخطوة ٢:** أدخل البيانات التالية:

| الحقل | القيمة |
|-------|--------|
| Name | مرشد الأدوية النفسية |
| Description | مساعد متخصص يشرح الأدوية النفسية ويبني معك خطة علمية مقترحة لطبيبك — بالعربية الدافئة |

**الخطوة ٣:** في **Instructions** — انسخ والصق محتوى:
```
chatgpt/system_prompt.md
```

**الخطوة ٤:** في **Knowledge** — ارفع نفس الملفات الـ 6 أعلاه

**الخطوة ٥:** في **Conversation Starters** — أضف:
```
عندي قلق من دواء بدأت آخده، ممكن تشرحلي؟
عاوز أوقف دوائي، إيه الطريقة الصح؟
بحس بأعراض جانبية من الدواء، هل ده طبيعي؟
اشرحلي دواء اسمه...
```

**الخطوة ٦:** في **Capabilities** — فعّل فقط:
- ✅ Web Search
- ❌ Image Generation (مش محتاج)

**الخطوة ٧:** في **Additional Settings** ← اختار **Anyone with the link**

**الخطوة ٨:** اضغط **Save** ← **Publish** ✅

---

## 📚 قاعدة المعرفة

### ما هو مرفق في هذا الـ Repo

```
knowledge/
└── PSYCHIATRIC_MEDICATION_COUNSELOR_v2.txt    ✅ مرفق — استخدمه مباشرة
```

هذا الملف يحتوي على:
- آليات الأدوية الرئيسية (SSRIs, SNRIs, BZDs, مثبتات المزاج, مضادات الذهان)
- قاموس الأسماء التجارية المصرية والعربية → الأسماء العلمية
- مبادئ التخفيض التدريجي العلمي
- مكتبة تشبيهات عربية جاهزة
- بروتوكول الطوارئ وأرقام الدعم النفسي

### المراجع الطبية (غير مرفقة — مطلوب الشراء)

| الكتاب | الرابط | الأهمية |
|--------|--------|---------|
| **Stahl's Essential Psychopharmacology** 5th Ed | [Amazon](https://www.amazon.com/dp/110883857X) · [VitalSource](https://www.vitalsource.com/products/stahl-39-s-essential-psychopharmacology-stephen-m-stahl-v9781108985857) | 🔴 أساسي |
| **Maudsley Prescribing Guidelines** 15th Ed 2025 | [الموقع الرسمي](https://www.maudsley-prescribing-guidelines.co.uk) | 🔴 أساسي |
| **Maudsley Deprescribing Guidelines** | [Amazon](https://www.amazon.com/dp/111982298X) | 🟡 موصى به |

### كيف تستخدم الكتب مع الـ Bot

بعد شراء الكتب، استخدم السكريبت المرفق لتقسيمها:

```bash
# تثبيت المكتبة
pip3 install pymupdf

# تقسيم الكتاب إلى فصول
python3 docs/split_book.py "stahl.pdf" "stahl_chapters"
```

ثم ارفع الفصول ذات الأولوية فقط (راجع [دليل الأولويات](docs/knowledge_priority.md))

---

## 🔐 الأمان والحدود الأخلاقية

هذا المشروع يلتزم بثلاثة مبادئ غير قابلة للتفاوض:

1. **لا يستبدل الطبيب** — كل رد يُنهى بتوجيه المريض لطبيبه المعالج
2. **لا يضمن نتائج** — يستخدم "في معظم الحالات" لا "مضمون"
3. **بروتوكول طوارئ فوري** — عند أي علامة خطر يتوقف ويُحيل للطوارئ

**أرقام الطوارئ المدرجة (مصر):**
- الإسعاف: **123**
- خط الصحة النفسية الرسمي: **16328**
- نجدة الطفل والأسرة: **16000**

---

## 🗂️ هيكل الـ Repository

```
psychiatric-medication-counselor/
│
├── README.md                          ← أنت هنا
├── LICENSE
│
├── gemini/
│   ├── README.md                      ← تعليمات Gemini مفصلة
│   └── system_prompt.md               ← الـ Prompt الكامل لـ Gemini
│
├── chatgpt/
│   ├── README.md                      ← تعليمات ChatGPT مفصلة
│   └── system_prompt.md               ← الـ Prompt الكامل لـ ChatGPT
│
├── knowledge/
│   └── PSYCHIATRIC_MEDICATION_COUNSELOR_v2.txt
│
├── docs/
│   ├── split_book.py                  ← سكريبت تقسيم الكتب
│   ├── knowledge_priority.md          ← دليل أولوية الفصول
│   └── gem_overview.html              ← صفحة تعريفية للمشاركة
│
└── assets/
    └── sammly-logo.webp
```

---

## 🤝 كيف تساهم

نرحب بمساهماتك في:

- **إضافة أسماء تجارية** لأدوية غير مدرجة في دول عربية أخرى
- **تحسين التشبيهات العربية** في قاعدة المعرفة
- **ترجمة التعليمات** للإنجليزية أو لغات أخرى
- **الإبلاغ عن أخطاء** في المعلومات الطبية

راجع [CONTRIBUTING.md](CONTRIBUTING.md) للتفاصيل.

> **قاعدة ذهبية:** أي معلومة طبية لازم يكون ليها مصدر موثوق.  
> لا تُضف بروتوكولات جرعات محددة — هذا خط أحمر ثابت.

---

## ⚠️ إخلاء المسؤولية

هذا المشروع أداة **تثقيفية فقط**. لا يُعدّ بديلاً عن الاستشارة الطبية المتخصصة. أي قرار يتعلق بالأدوية يجب أن يتم بإشراف طبيب مؤهل.

*This project is for educational purposes only and does not constitute medical advice.*

---

## 📄 الرخصة

MIT License — يمكنك الاستخدام والتعديل والمشاركة بحرية مع ذكر المصدر.

---

<div align="center">

صُنع بعناية لخدمة المريض العربي 🤍

**من [صمملي لحلول الأعمال التقنية](https://sammly.com)**

⭐ أعطنا نجمة إذا أفادك

</div>
