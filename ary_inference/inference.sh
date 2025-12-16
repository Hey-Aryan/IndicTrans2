#!/bin/bash

# Simple bash wrapper for inference using the base checkpoint
# Usage: bash inference.sh <input_file> <output_file> <src_lang> <tgt_lang>
# Example: bash inference.sh input.txt output.txt hin_Deva eng_Latn

if [ $# -lt 4 ]; then
    echo "Usage: bash inference.sh <input_file> <output_file> <src_lang> <tgt_lang>"
    echo ""
    echo "Example: bash inference.sh input.txt output.txt hin_Deva eng_Latn"
    echo ""
    echo "Supported source/target languages (FLORES codes):"
    echo "  asm_Beng: Assamese"
    echo "  ben_Beng: Bengali"
    echo "  brx_Deva: Bodo"
    echo "  doi_Deva: Dogri"
    echo "  eng_Latn: English"
    echo "  gom_Deva: Konkani"
    echo "  guj_Gujr: Gujarati"
    echo "  hin_Deva: Hindi"
    echo "  kan_Knda: Kannada"
    echo "  kas_Arab: Kashmiri (Arabic)"
    echo "  mai_Deva: Maithili"
    echo "  mal_Mlym: Malayalam"
    echo "  mar_Deva: Marathi"
    echo "  mni_Mtei: Manipuri (Meitei)"
    echo "  npi_Deva: Nepali"
    echo "  ory_Orya: Odia"
    echo "  pan_Guru: Punjabi"
    echo "  san_Deva: Sanskrit"
    echo "  sat_Olck: Santali"
    echo "  snd_Arab: Sindhi (Arabic)"
    echo "  tam_Taml: Tamil"
    echo "  tel_Telu: Telugu"
    echo "  urd_Arab: Urdu"
    exit 1
fi

INFNAME=$1
OUTFNAME=$2
SRC_LANG=$3
TGT_LANG=$4

# Call the existing joint_translate.sh script
CKPT_DIR="base_checkpoint/indic-en-preprint/fairseq_model"

echo "Input file: $INFNAME"
echo "Output file: $OUTFNAME"
echo "Source language: $SRC_LANG"
echo "Target language: $TGT_LANG"
echo "Checkpoint directory: $CKPT_DIR"
echo ""

bash joint_translate.sh "$INFNAME" "$OUTFNAME" "$SRC_LANG" "$TGT_LANG" "$CKPT_DIR"
