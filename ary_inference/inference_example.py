#!/usr/bin/env python3
"""
Example inference script for IndicTrans2 using the base Indic-En checkpoint.

*** NOTE: This checkpoint is for INDIC-TO-ENGLISH translation only ***

Usage:
    python inference_example.py
"""

import sys
import os

# Add parent directory to path to find inference module
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from inference.engine import Model

# Path to your checkpoint directory (relative to parent directory)
parent_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CKPT_DIR = os.path.join(parent_dir, "base_checkpoint/indic-en-preprint/fairseq_model")

# Initialize model (using fairseq backend)
print("Loading model...")
model = Model(CKPT_DIR, model_type="fairseq")

# Example 1: Translate a single sentence
print("\n" + "="*60)
print("Example 1: Single sentence translation (Hindi to English)")
print("="*60)

hindi_text = "नमस्ते, आप कैसे हैं?"
src_lang = "hin_Deva"
tgt_lang = "eng_Latn"

translated = model.translate_paragraph(hindi_text, src_lang, tgt_lang)
print(f"Source ({src_lang}): {hindi_text}")
print(f"Translation ({tgt_lang}): {translated}")

# Example 2: Translate multiple sentences (batch)
print("\n" + "="*60)
print("Example 2: Batch translation (Tamil to English)")
print("="*60)

tamil_sentences = [
    "வணக்கம், நீங்கள் எப்படி உள்ளீர்கள்?",
    "இது ஒரு சோதனை வாக்கியம்.",
    "IndicTrans2 என்பது ஒரு சிறந்த மொழிபெயர்ப்பு மாதிரி."
]

src_lang = "tam_Taml"
tgt_lang = "eng_Latn"

print(f"\nTranslating {len(tamil_sentences)} Tamil sentences to English...")
translations = model.batch_translate(tamil_sentences, src_lang, tgt_lang)

for i, (src, tgt) in enumerate(zip(tamil_sentences, translations), 1):
    print(f"\n{i}. Source: {src}")
    print(f"   Target: {tgt}")

# Example 3: Translate paragraph (Telugu to English)
print("\n" + "="*60)
print("Example 3: Paragraph translation (Telugu to English)")
print("="*60)

telugu_paragraph = """IndicTrans2 అనేది ఓపెన్ సోర్స్ ట్రాన్స్‌ఫార్మర్-ఆధారిత బహుభాషా NMT మోడల్. 
ఇది అన్ని 22 నిర్ధారిత ఇండిక్ భాషల్లో ఉচ్చ-నాణ్యత అనువాదాలను సమర్థిస్తుంది."""

src_lang = "tel_Telu"
tgt_lang = "eng_Latn"

print(f"Source paragraph ({src_lang}):\n{telugu_paragraph}")
translated_para = model.translate_paragraph(telugu_paragraph, src_lang, tgt_lang)
print(f"\nTranslated paragraph ({tgt_lang}):\n{translated_para}")

# Example 4: Translate from English to Indic
print("\n" + "="*60)
print("Example 4: Tamil to English translation")
print("="*60)

tamil_text = "வணக்கம்"
src_lang = "tam_Taml"
tgt_lang = "eng_Latn"

translated = model.translate_paragraph(tamil_text, src_lang, tgt_lang)
print(f"Source ({src_lang}): {tamil_text}")
print(f"Translation ({tgt_lang}): {translated}")

print("\n" + "="*60)
print("Inference examples completed!")
print("="*60)
print("\nIMPORTANT: This checkpoint is for INDIC-TO-ENGLISH translation ONLY")
print("Supported source languages: All 22 Indic languages (see list below)")
print("Target language: English (eng_Latn) only")

# Supported languages (FLORES codes):
SUPPORTED_LANGS = {
    "asm_Beng": "Assamese",
    "ben_Beng": "Bengali",
    "brx_Deva": "Bodo",
    "doi_Deva": "Dogri",
    "eng_Latn": "English",
    "gom_Deva": "Konkani",
    "guj_Gujr": "Gujarati",
    "hin_Deva": "Hindi",
    "kan_Knda": "Kannada",
    "kas_Arab": "Kashmiri (Arabic)",
    "mai_Deva": "Maithili",
    "mal_Mlym": "Malayalam",
    "mar_Deva": "Marathi",
    "mni_Mtei": "Manipuri (Meitei)",
    "npi_Deva": "Nepali",
    "ory_Orya": "Odia",
    "pan_Guru": "Punjabi",
    "san_Deva": "Sanskrit",
    "sat_Olck": "Santali",
    "snd_Arab": "Sindhi (Arabic)",
    "tam_Taml": "Tamil",
    "tel_Telu": "Telugu",
    "urd_Arab": "Urdu",
}

print("\nSupported languages (FLORES codes):")
for code, lang in sorted(SUPPORTED_LANGS.items()):
    print(f"  {code}: {lang}")
