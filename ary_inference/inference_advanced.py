#!/usr/bin/env python3
"""
Advanced inference script for IndicTrans2 supporting Indic-to-English translation.

*** NOTE: This checkpoint is for INDIC-TO-ENGLISH translation only ***
- Source: Any of 22 Indic languages
- Target: English (eng_Latn) only

Features:
- Translate from file or command line
- Support for all 22 Indic languages
- Batch processing with progress bar
- Save translations to output file
- Display sample outputs

Usage:
    python inference_advanced.py --help
"""

import argparse
import sys
import os

# Add parent directory to path to find inference module
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import sys
from pathlib import Path
from inference.engine import Model
from tqdm import tqdm

SUPPORTED_LANGS = {
    "asm_Beng": "Assamese",
    "ben_Beng": "Bengali",
    "brx_Deva": "Bodo",
    "doi_Deva": "Dogri",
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
    "eng_Latn": "English",
}

def list_languages():
    """List all supported source languages (Indic)."""
    print("Supported SOURCE languages (FLORES codes) - Indic only:")
    for code, lang in sorted(SUPPORTED_LANGS.items()):
        print(f"  {code}: {lang}")
    print("\nTarget language: eng_Latn (English) - ONLY option for this checkpoint")

def main():
    parser = argparse.ArgumentParser(
        description="Translate text using IndicTrans2",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Translate from file
  python inference_advanced.py -i input.txt -o output.txt -s hin_Deva -t eng_Latn
  
  # Translate single sentence
  python inference_advanced.py -t "नमस्ते" -s hin_Deva -t eng_Latn
  
  # List all supported languages
  python inference_advanced.py --list-languages
  
  # Batch size
  python inference_advanced.py -i large_input.txt -o output.txt -s hin_Deva -t eng_Latn -b 64
        """
    )
    
    parser.add_argument('--list-languages', action='store_true', help='List all supported languages and exit')
    parser.add_argument('-i', '--input', type=str, help='Input file path (one sentence per line)')
    parser.add_argument('-o', '--output', type=str, help='Output file path')
    parser.add_argument('-s', '--source', type=str, help='Source language (FLORES code)')
    parser.add_argument('-t', '--target', type=str, help='Target language (FLORES code)')
    parser.add_argument('-b', '--batch-size', type=int, default=32, help='Batch size (default: 32)')
    
    # Get default checkpoint path relative to parent directory
    parent_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    default_ckpt = os.path.join(parent_dir, 'base_checkpoint/indic-en-preprint/fairseq_model')
    
    parser.add_argument('--checkpoint', type=str, 
                       default=default_ckpt,
                       help='Path to checkpoint directory')
    parser.add_argument('--samples', type=int, default=3, help='Number of sample translations to display (default: 3)')
    parser.add_argument('text', nargs='?', help='Text to translate (use -i for file input)')
    
    args = parser.parse_args()
    
    # Handle list languages
    if args.list_languages:
        list_languages()
        return
    
    # Validate language codes
    if not args.source or not args.target:
        print("Error: --source and --target are required")
        parser.print_help()
        sys.exit(1)
    
    if args.source not in SUPPORTED_LANGS:
        print(f"Error: Unknown source language '{args.source}'")
        print("This checkpoint only supports Indic-to-English translation")
        print("Use --list-languages to see supported source languages")
        sys.exit(1)
    
    if args.target != "eng_Latn":
        print(f"Error: Target language must be 'eng_Latn' (English)")
        print(f"Got '{args.target}' instead")
        print("This checkpoint only supports Indic-to-English translation")
        sys.exit(1)
    
    # Get input text
    if args.input:
        if not Path(args.input).exists():
            print(f"Error: Input file '{args.input}' not found")
            sys.exit(1)
        print(f"Reading from file: {args.input}")
        with open(args.input, 'r', encoding='utf-8') as f:
            sentences = [line.strip() for line in f if line.strip()]
    elif args.text:
        sentences = [args.text]
    else:
        parser.print_help()
        sys.exit(1)
    
    if not sentences:
        print("Error: No input text to translate")
        sys.exit(1)
    
    print(f"Source language: {args.source} ({SUPPORTED_LANGS[args.source]})")
    print(f"Target language: {args.target} ({SUPPORTED_LANGS[args.target]})")
    print(f"Checkpoint: {args.checkpoint}")
    print()
    
    # Load model
    print("Loading model...")
    try:
        model = Model(args.checkpoint, model_type="fairseq")
    except Exception as e:
        print(f"Error loading model: {e}")
        sys.exit(1)
    
    # Translate
    print(f"Translating {len(sentences)} sentence(s)...")
    translations = []
    
    # Process in batches with progress bar
    for i in tqdm(range(0, len(sentences), args.batch_size), desc="Translating"):
        batch = sentences[i:i+args.batch_size]
        batch_translations = model.batch_translate(batch, args.source, args.target)
        translations.extend(batch_translations)
    
    # Save output if specified
    if args.output:
        output_path = Path(args.output)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        
        with open(output_path, 'w', encoding='utf-8') as f:
            for translation in translations:
                f.write(translation + '\n')
        print(f"\nTranslations saved to: {output_path}")
    
    # Display samples
    print("\n" + "="*70)
    print(f"Sample translations (first {min(args.samples, len(translations))} sentences):")
    print("="*70)
    for i, (src, tgt) in enumerate(zip(sentences[:args.samples], translations[:args.samples]), 1):
        print(f"\n{i}. [{SUPPORTED_LANGS[args.source]}] {src}")
        print(f"   [{SUPPORTED_LANGS[args.target]}] {tgt}")
    print("\n" + "="*70)
    print("Translation completed successfully!")

if __name__ == "__main__":
    main()
