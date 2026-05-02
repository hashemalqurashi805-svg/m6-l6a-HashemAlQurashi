import spacy
from transformers import pipeline
import pandas as pd

# تحميل النماذج المطلوبة
# نموذج spaCy متعدد اللغات
nlp_spacy = spacy.load("xx_ent_wiki_sm")

# نموذج Hugging Face للتعرف على الكيانات (NER)
ner_hf = pipeline("ner", model="Davlan/xlm-roberta-base-wikiann-ner", aggregation_strategy="simple")

# إعداد بيانات تجريبية (تأكد من وجود ملفك الأصلي لاحقاً)
data = {
    "text": [
        "The climate crisis is affecting agriculture in Jordan and the United States.",
        "تؤثر أزمة المناخ بشكل كبير على الزراعة في الأردن والولايات المتحدة."
    ],
    "lang": ["en", "ar"]
}
df = pd.DataFrame(data)

# وظيفة لتوحيد التسميات (Labels) بين النماذج
def map_label(label):
    mapping = {
        "PER": "PERSON", "LOC": "GPE", "ORG": "ORG", "LABEL_0": "O"
    }
    return mapping.get(label, label)

print("--- جاري معالجة الكيانات المسماة ---")

all_results = []

for idx, row in df.iterrows():
    # معالجة spaCy
    doc = nlp_spacy(row['text'])
    for ent in doc.ents:
        all_results.append({
            "Language": row['lang'], "Model": "spaCy", 
            "Entity": ent.text, "Type": map_label(ent.label_)
        })
    
    # معالجة Hugging Face
    hf_ents = ner_hf(row['text'])
    for ent in hf_ents:
        all_results.append({
            "Language": row['lang'], "Model": "Hugging Face", 
            "Entity": ent['word'], "Type": map_label(ent['entity_group'])
        })

# عرض النتائج في جدول
results_df = pd.DataFrame(all_results)
print(results_df)

# حفظ النتائج للاستخدام في التحليل
results_df.to_csv("data/ner_comparison_results.csv", index=False)