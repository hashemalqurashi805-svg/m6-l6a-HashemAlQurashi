1. تحليل مقارنة نماذج NER
بناءً على النتائج المستخرجة، نلاحظ تفوق نموذج Hugging Face (XLM-RoBERTa) في التعامل مع اللغة العربية مقارنة بنموذج spaCy (xx_ent_wiki_sm). بينما استخرج Hugging Face كيانات مثل "الأردن" و"الولايات المتحدة" بشكل دقيق كـ GPE و ORG، واجه spaCy صعوبة في تمييزها أو صنفها بشكل خاطئ (مثل تصنيف "تؤثر" كـ PERSON في بعض الحالات نتيجة تشابه الصيغ الصرفية).

2. التحديات اللغوية وأهمية النماذج ثنائية اللغة
التحديات: تكمن صعوبة اللغة العربية في غياب الحروف الكبيرة (Capitalization) التي تعتمد عليها النماذج الإنجليزية لتمييز الأسماء، بالإضافة إلى "التعقيد الصرفي" حيث يمكن للكلمة الواحدة أن تحتوي على سوابق ولواحق تشتت النموذج.

الأهمية في سياق الأردن: في بيئات العمل المهنية في الأردن، غالباً ما تكون التقارير والمستندات "هجينة" (مزيج من العربية والإنجليزية). لذا، فإن استخدام أنظمة معالجة لغة طبيعية (NLP) ثنائية اللغة ضروري لضمان تحليل دقيق للبيانات دون الحاجة لفصل النصوص أو فقدان السياق.


1. NER Model Comparison Analysis
Based on the extracted results, there is a clear performance gap between the Hugging Face (XLM-RoBERTa) model and the spaCy (xx_ent_wiki_sm) model when handling Arabic text. While Hugging Face accurately identified entities such as "Jordan" and "United States" as GPE and ORG, spaCy struggled with Arabic morphology, sometimes misclassifying verbs or common words as entities. In contrast, both models performed reliably on English text, but Hugging Face showed superior cross-lingual consistency.

2. Linguistic Challenges and Professional Significance
Linguistic Challenges: Arabic presents unique challenges for NER, such as the lack of capitalization (which English models rely on heavily) and a highly complex morphological structure. Preﬁxes and sufﬁxes attached to names often confuse models that are not specifically optimized for the Arabic language.

Significance in the Jordanian Context: In professional environments in Jordan, data and reports are frequently bilingual or contain "code-switching". Implementing robust multilingual NLP systems is essential for local organizations to automate data extraction from mixed-language documents without losing accuracy or context.