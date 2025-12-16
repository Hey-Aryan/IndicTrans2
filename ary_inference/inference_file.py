#!/usr/bin/env python3
"""
Inference script for IndicTrans2 that reads from input file and writes to output file.

Usage:
    python inference_file.py <input_file> <output_file> <source_language> <target_language>
    python3 ary_inference/inference_file.py ary_inference/test_input.txt ary_inference/test_output.txt hin_Deva eng_Latn
    
Example:
    python inference_file.py input.txt output.txt hin_Deva eng_Latn
"""

import sys
import os

# Add parent directory to path to find inference module
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from inference.engine import Model

def main():
    if len(sys.argv) != 5:
        print("Usage: python inference_file.py <input_file> <output_file> <src_lang> <tgt_lang>")
        print("\nExample: python inference_file.py input.txt output.txt hin_Deva eng_Latn")
        print("\n*** NOTE: This checkpoint is for INDIC-TO-ENGLISH translation only ***")
        print("Source language must be an Indic language, target must be eng_Latn")
        print("\nSupported source languages (FLORES codes):")
        langs = {
            "asm_Beng": "Assamese", "ben_Beng": "Bengali", "brx_Deva": "Bodo",
            "doi_Deva": "Dogri", "eng_Latn": "English", "gom_Deva": "Konkani",
            "guj_Gujr": "Gujarati", "hin_Deva": "Hindi", "kan_Knda": "Kannada",
            "kas_Arab": "Kashmiri (Arabic)", "mai_Deva": "Maithili", "mal_Mlym": "Malayalam",
            "mar_Deva": "Marathi", "mni_Mtei": "Manipuri", "npi_Deva": "Nepali",
            "ory_Orya": "Odia", "pan_Guru": "Punjabi", "san_Deva": "Sanskrit",
            "sat_Olck": "Santali", "snd_Arab": "Sindhi (Arabic)", "tam_Taml": "Tamil",
            "tel_Telu": "Telugu", "urd_Arab": "Urdu",
        }
        for code, lang in sorted(langs.items()):
            print(f"  {code}: {lang}")
        sys.exit(1)
    
    input_file = sys.argv[1]
    output_file = sys.argv[2]
    src_lang = sys.argv[3]
    tgt_lang = sys.argv[4]
    
    # Validate: this checkpoint is Indic-to-English only
    indic_langs = {"asm_Beng", "ben_Beng", "brx_Deva", "doi_Deva", "gom_Deva", "guj_Gujr", 
                   "hin_Deva", "kan_Knda", "kas_Arab", "mai_Deva", "mal_Mlym", "mar_Deva",
                   "mni_Mtei", "npi_Deva", "ory_Orya", "pan_Guru", "san_Deva", "sat_Olck", 
                   "snd_Arab", "tam_Taml", "tel_Telu", "urd_Arab"}
    
    if src_lang not in indic_langs:
        print(f"ERROR: Source language '{src_lang}' is not supported.")
        print("This checkpoint only supports Indic-to-English translation.")
        sys.exit(1)
    
    if tgt_lang != "eng_Latn":
        print(f"ERROR: Target language must be 'eng_Latn' (English).")
        print(f"Got '{tgt_lang}' instead.")
        sys.exit(1)
    
    # Get checkpoint path relative to parent directory
    parent_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    ckpt_dir = os.path.join(parent_dir, "base_checkpoint/indic-en-preprint/fairseq_model")
    
    print(f"Loading model from {ckpt_dir}...")
    model = Model(ckpt_dir, model_type="fairseq")
    
    print(f"Reading input from {input_file}...")
    with open(input_file, 'r', encoding='utf-8') as f:
        sentences = [line.strip() for line in f if line.strip()]
    
    print(f"Translating {len(sentences)} sentences from {src_lang} to {tgt_lang}...")
    translations = model.batch_translate(sentences, src_lang, tgt_lang)
    
    print(f"Writing output to {output_file}...")
    with open(output_file, 'w', encoding='utf-8') as f:
        for translation in translations:
            f.write(translation + '\n')
    
    print("Translation completed!")
    print(f"\nSample translations:")
    for src, tgt in zip(sentences[:3], translations[:3]):
        print(f"  {src} -> {tgt}")

if __name__ == "__main__":
    main()
