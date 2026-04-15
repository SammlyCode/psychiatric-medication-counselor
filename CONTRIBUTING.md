# كيف تساهم — Contributing Guide

شكراً لاهتمامك. كل مساهمة تساعد مريضاً حقيقياً.

---

## أنواع المساهمات المرحب بها

### ١. إضافة أسماء تجارية
لو تعرف اسم دواء نفسي شائع في بلدك مش موجود:
- افتح `knowledge/PSYCHIATRIC_MEDICATION_COUNSELOR_v2.txt`
- أضفه في **Section 2** بنفس الصيغة:
```
اسم_تجاري → Generic Name (drug class)
```

### ٢. تحسين التشبيهات العربية
- افتح **Section 4** في الـ knowledge file
- أضف تشبيهك مع ذكر المفهوم العلمي اللي بيشرحه

### ٣. دول عربية أخرى
الـ knowledge base حالياً مركّز على مصر.  
لو من السعودية أو الخليج أو المغرب — أضف الأسماء التجارية الشائعة عندك.

### ٤. تقرير خطأ طبي
افتح Issue وأذكر:
- الادعاء الخاطئ
- المصدر الطبي الصحيح
- الاقتراح البديل

---

## خطوات المساهمة

```bash
# ١. Fork الـ repo
# ٢. Clone
git clone https://github.com/Sammly/psychiatric-medication-counselor

# ٣. Branch جديد
git checkout -b add-saudi-drug-names

# ٤. عدّل واحفظ
# ٥. Commit
git commit -m "Add: Saudi trade names for benzodiazepines"

# ٦. Push وافتح Pull Request
git push origin add-saudi-drug-names
```

---

## القواعد الثابتة

- ✅ كل معلومة طبية لازم يكون ليها مصدر موثوق
- ✅ التشبيهات لازم تكون دقيقة علمياً
- ❌ لا تضف بروتوكولات جرعات محددة — خط أحمر ثابت
- ❌ لا تعدل بروتوكول الطوارئ أو الحدود الأخلاقية للـ prompt
