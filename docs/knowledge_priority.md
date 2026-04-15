# دليل أولويات فصول الكتب

## بعد شراء الكتب وتقسيمها بالسكريبت، ارفع هذه الفصول فقط

---

## Stahl's Essential Psychopharmacology (5th Edition)

### 🔴 أولوية قصوى — ارفع أولاً
| الفصل | السبب |
|-------|-------|
| Chemical Neurotransmission | أساس فهم كل الأدوية |
| Transporters, Receptors & Enzymes | آليات عمل الأدوية |
| Treatments for Mood Disorders (Antidepressants) | SSRIs, SNRIs |
| Anxiety, Trauma & Treatment | البنزوديازيبينات والقلق |

### 🟡 أولوية عالية — ارفع ثانياً
| الفصل | السبب |
|-------|-------|
| Psychosis & Schizophrenia | مضادات الذهان |
| Targeting Dopamine & Serotonin | آليات مضادات الذهان |
| Mood Disorders & Neurotransmitter Networks | الاكتئاب |

### ❌ لا تحتاجها
- Cover, Half-title, Title, Copyright, Contents, Preface, CME
- Chronic Pain, Sleep Disorders, ADHD, Dementia, Addiction
- References, Index

---

## Maudsley Prescribing Guidelines (15th Edition)

### 🔴 أولوية قصوى
| الفصل | السبب |
|-------|-------|
| Chapter 3: Depression & Anxiety Disorders | البروتوكولات العلاجية |
| Chapter 2: Bipolar Disorder | مثبتات المزاج |
| Chapter 11: Pharmacokinetics | عمر النصف والجرعات |

### 🟡 أولوية عالية
| الفصل | السبب |
|-------|-------|
| Chapter 1: Schizophrenia | مضادات الذهان |
| Chapter 14: Prescribing Psychotropics | بروتوكولات التوقف |
| Chapter 15: Miscellany | معلومات متنوعة مهمة |

### ❌ لا تحتاجها
- المقدمات والمحتويات والاختصارات
- Chapter 5: Children & Adolescents
- Chapter 6: Older People
- Chapter 7: Pregnancy & Breastfeeding
- Chapter 8: Hepatic & Renal Impairment
- Chapter 12: Other Substances
- Index, EULA

---

## كيف تدمج الفصول قبل الرفع

استخدم سكريبت الدمج:

```bash
python3 docs/split_book.py "stahl.pdf" "stahl_chapters"
```

ثم ادمج الفصول ذات الأولوية القصوى:

```python
# مثال: دمج فصول Stahl الأساسية
merge_pdfs([
    "stahl_chapters/08_Chemical_Neurotransmission.pdf",
    "stahl_chapters/09_Transporters_Receptors.pdf",
    "stahl_chapters/10_Ion_Channels.pdf",
], "MERGED_01_stahl_neuroscience.pdf")
```

---

## الحد الأقصى للملفات

| المنصة | الحد |
|--------|------|
| Gemini Gem | 10 ملفات |
| ChatGPT GPT | 20 ملف |

**الهدف:** 6 ملفات مدمجة + 1 txt = 7 ملفات كافية تماماً.
