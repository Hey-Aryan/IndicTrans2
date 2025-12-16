# IndicTrans2 Inference Guide - Indic-to-English (Indic-En)

This guide shows you how to perform **Indic-to-English** inference using the base `indic-en-preprint` checkpoint located at:
```
base_checkpoint/indic-en-preprint/fairseq_model/
```

## ⚠️ Important: Checkpoint Limitations

**This checkpoint is for INDIC-TO-ENGLISH translation ONLY**
- **Source languages**: All 22 Indic languages
- **Target language**: English (eng_Latn) only

If you need English-to-Indic or Indic-to-Indic translation, you'll need the corresponding checkpoint.

## Quick Start

### Option 1: Using Python (Recommended)

#### Simple Interactive Example
```bash
python3 inference_example.py
```

This runs examples including:
- Single sentence translation (Hindi → English)
- Batch translation (Tamil → English)
- Paragraph translation (Telugu → English)
- English → Hindi translation

#### File-based Translation
```bash
python3 inference_file.py input.txt output.txt hin_Deva eng_Latn
```

Parameters:
- `input.txt` - Input file with one sentence per line
- `output.txt` - Output file for translations
- `hin_Deva` - Source language (FLORES code)
- `eng_Latn` - Target language (FLORES code)

#### Python API (Custom Code)
```python
from inference.engine import Model

# Initialize model
model = Model("base_checkpoint/indic-en-preprint/fairseq_model", model_type="fairseq")

# Single sentence
translated = model.translate_paragraph("नमस्ते", "hin_Deva", "eng_Latn")

# Batch of sentences
sentences = ["नमस्ते", "धन्यवाद", "आप कैसे हैं?"]
translations = model.batch_translate(sentences, "hin_Deva", "eng_Latn")
```

### Option 2: Using Bash Script
```bash
bash inference.sh input.txt output.txt hin_Deva eng_Latn
```

This is a wrapper around the existing `joint_translate.sh` script.

## Supported Languages (FLORES Codes)

**Source Languages (22 Indic languages):**

| Code | Language | Script |
|------|----------|--------|
| asm_Beng | Assamese | Bengali |
| ben_Beng | Bengali | Bengali |
| brx_Deva | Bodo | Devanagari |
| doi_Deva | Dogri | Devanagari |
| gom_Deva | Konkani | Devanagari |
| guj_Gujr | Gujarati | Gujarati |
| hin_Deva | Hindi | Devanagari |
| kan_Knda | Kannada | Kannada |
| kas_Arab | Kashmiri (Arabic) | Perso-Arabic |
| mai_Deva | Maithili | Devanagari |
| mal_Mlym | Malayalam | Malayalam |
| mar_Deva | Marathi | Devanagari |
| mni_Mtei | Manipuri (Meitei) | Meitei |
| npi_Deva | Nepali | Devanagari |
| ory_Orya | Odia | Odia |
| pan_Guru | Punjabi | Gurmukhi |
| san_Deva | Sanskrit | Devanagari |
| sat_Olck | Santali | Ol Chiki |
| snd_Arab | Sindhi (Arabic) | Perso-Arabic |
| tam_Taml | Tamil | Tamil |
| tel_Telu | Telugu | Telugu |
| urd_Arab | Urdu | Perso-Arabic |

**Target Language:**
- **eng_Latn**: English (only supported target)

## Examples

### Hindi to English
```bash
echo "नमस्ते, आप कैसे हैं?" > input.txt
python3 inference_file.py input.txt output.txt hin_Deva eng_Latn
cat output.txt
# Output: Hello, how are you?
```

### Tamil to English
```bash
echo "வணக்கம்" > input.txt
python3 inference_file.py input.txt output.txt tam_Taml eng_Latn
cat output.txt
```

### English to Hindi
```bash
echo "Hello, how are you?" > input.txt
python3 inference_file.py input.txt output.txt eng_Latn hin_Deva
cat output.txt
# ERROR: This checkpoint only supports Indic-to-English translation
```

Use the **en-indic** checkpoint instead for English-to-Indic translation.

### Batch Processing Multiple Languages
```python
from inference.engine import Model

model = Model("base_checkpoint/indic-en-preprint/fairseq_model", model_type="fairseq")

# Translate from multiple Indian languages to English
languages = ["hin_Deva", "tam_Taml", "tel_Telu", "ben_Beng", "kan_Knda"]

for lang in languages:
    with open(f"input_{lang}.txt", 'r', encoding='utf-8') as f:
        sentences = [line.strip() for line in f]
    
    translations = model.batch_translate(sentences, lang, "eng_Latn")
    
    with open(f"output_{lang}.txt", 'w', encoding='utf-8') as f:
        for trans in translations:
            f.write(trans + '\n')
```

## Checkpoint Structure

```
base_checkpoint/indic-en-preprint/fairseq_model/
├── model/
│   └── checkpoint_best.pt       # The actual model weights
├── vocab/
│   ├── model.SRC                # Source language SentencePiece model
│   ├── model.TGT                # Target language SentencePiece model
│   ├── vocab.SRC                # Source vocabulary
│   └── vocab.TGT                # Target vocabulary
└── final_bin/
    ├── dict.SRC.txt             # Fairseq source dictionary
    └── dict.TGT.txt             # Fairseq target dictionary
```

## Advanced Usage

### Using the Engine API directly

```python
from inference.engine import Model

# Initialize model
ckpt_dir = "base_checkpoint/indic-en-preprint/fairseq_model"
model = Model(ckpt_dir, model_type="fairseq")

# Methods available:
# 1. batch_translate - for multiple sentences
sentences = ["Hello", "How are you?"]
translations = model.batch_translate(sentences, "eng_Latn", "hin_Deva")

# 2. translate_paragraph - for paragraphs (auto sentence splitting)
paragraph = "Hello. How are you? I am fine."
translation = model.translate_paragraph(paragraph, "eng_Latn", "hin_Deva")
```

### Monitoring Translation Progress
```python
from inference.engine import Model
from tqdm import tqdm

model = Model("base_checkpoint/indic-en-preprint/fairseq_model", model_type="fairseq")

sentences = ["Sentence 1", "Sentence 2", ...]

# Manual translation with progress bar
translations = []
for sent in tqdm(sentences, desc="Translating"):
    trans = model.batch_translate([sent], "eng_Latn", "hin_Deva")
    translations.extend(trans)
```

## Performance Tips

1. **Batch Translation**: Use `batch_translate()` for multiple sentences - it's much faster than translating one by one
2. **GPU**: The model runs on GPU if available. Ensure CUDA is properly configured
3. **Sentence Length**: Long sentences (>256 tokens) are truncated. Keep sentences reasonably short for best results
4. **Memory**: For very large batches, consider splitting into smaller chunks

## Troubleshooting

### Issue: "No module named 'inference'"
**Solution**: Make sure you're running the script from the repository root:
```bash
cd /workspaces/IndicTrans2
python3 inference_file.py ...
```

### Issue: "CUDA out of memory"
**Solution**: Reduce batch size or translate smaller chunks:
```python
# Process in smaller batches
batch_size = 32
for i in range(0, len(sentences), batch_size):
    batch = sentences[i:i+batch_size]
    translations = model.batch_translate(batch, src_lang, tgt_lang)
```

### Issue: Poor translation quality
**Possible solutions**:
- Check source language code is correct
- Ensure sentences are properly formatted
- Try with shorter sentences
- Check if language pair is supported (22 Indic languages + English)

## References

- **Main Paper**: https://arxiv.org/abs/2305.16307
- **GitHub**: https://github.com/AI4Bharat/IndicTrans2
- **HuggingFace Models**: https://huggingface.co/ai4bharat
- **Language Codes**: Uses FLORES-200 language codes

## Notes

- This checkpoint (**indic-en-preprint**) is trained for 22 Indian languages to English translation
- Source: Any of the 22 Indic languages
- Target: English only (eng_Latn)
- Translation quality is optimized for general domain text
- Maximum input length: 256 tokens (longer sentences are truncated)
- If you need **English-to-Indic** translation, use the **en-indic** checkpoint instead
- If you need **Indic-to-Indic** translation, use the **indic-indic** checkpoint instead
