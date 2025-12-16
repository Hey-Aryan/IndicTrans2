# Quick Start Guide - IndicTrans2 Inference

You can now perform inference using your base checkpoint at:
```
base_checkpoint/indic-en-preprint/fairseq_model/
```

## 3 Quick Ways to Run Inference

### 1️⃣ Simple Command (File-based)
```bash
python3 inference_file.py input.txt output.txt hin_Deva eng_Latn
```
- **input.txt**: File with one sentence per line
- **output.txt**: Where translations will be saved
- **hin_Deva**: Source language code
- **eng_Latn**: Target language code

### 2️⃣ Advanced Command (with progress bar and options)
```bash
python3 inference_advanced.py -i input.txt -o output.txt -s hin_Deva -t eng_Latn -b 64
```
- `-i`: Input file
- `-o`: Output file
- `-s`: Source language
- `-t`: Target language
- `-b`: Batch size (optional)

### 3️⃣ Python API (for custom code)
```python
from inference.engine import Model

model = Model("base_checkpoint/indic-en-preprint/fairseq_model", model_type="fairseq")

# Single sentence
result = model.translate_paragraph("नमस्ते", "hin_Deva", "eng_Latn")
print(result)  # Output: Hi

# Multiple sentences
sentences = ["नमस्ते", "धन्यवाद", "कैसे हैं?"]
translations = model.batch_translate(sentences, "hin_Deva", "eng_Latn")
```

## Supported Languages (23 total)

**22 Indic Languages + English:**

| Code | Language | Code | Language |
|------|----------|------|----------|
| hin_Deva | Hindi | tam_Taml | Tamil |
| ben_Beng | Bengali | tel_Telu | Telugu |
| mar_Deva | Marathi | kan_Knda | Kannada |
| guj_Gujr | Gujarati | mal_Mlym | Malayalam |
| pan_Guru | Punjabi | ory_Orya | Odia |
| urd_Arab | Urdu | eng_Latn | English |
| asm_Beng | Assamese | npi_Deva | Nepali |
| brx_Deva | Bodo | san_Deva | Sanskrit |
| doi_Deva | Dogri | sat_Olck | Santali |
| gom_Deva | Konkani | kas_Arab | Kashmiri |
| mai_Deva | Maithili | snd_Arab | Sindhi |
| mni_Mtei | Manipuri | - | - |

## Usage Examples

### Hindi to English
```bash
# Create input file
echo "नमस्ते, आप कैसे हैं?" > input.txt

# Run translation
python3 inference_file.py input.txt output.txt hin_Deva eng_Latn

# View output
cat output.txt
# Output: Hi, how are you?
```

### Tamil to English
```bash
python3 inference_file.py tamil.txt tamil_output.txt tam_Taml eng_Latn
```

### English to Hindi
```bash
python3 inference_file.py english.txt hindi_output.txt eng_Latn hin_Deva
```

### Multiple language pairs (batch)
```bash
# Hindi to English
python3 inference_file.py hindi.txt hindi_eng.txt hin_Deva eng_Latn

# Tamil to English
python3 inference_file.py tamil.txt tamil_eng.txt tam_Taml eng_Latn

# Kannada to English
python3 inference_file.py kannada.txt kannada_eng.txt kan_Knda eng_Latn
```

## What You Need to Know

✅ **Already set up:**
- Model checkpoint loaded: `base_checkpoint/indic-en-preprint/fairseq_model/`
- Inference scripts created
- All dependencies available

📝 **Input format:**
- Plain text files
- One sentence per line (for `inference_file.py`)
- UTF-8 encoding

⚡ **Performance:**
- First run takes ~20-30 seconds (model loading)
- Subsequent translations are faster
- GPU accelerated (if available)
- Batch processing recommended for speed

## Files Created

| File | Purpose |
|------|---------|
| `inference_file.py` | Simple file-based translation |
| `inference_advanced.py` | Advanced CLI with progress bar |
| `inference_example.py` | Example usage showcasing features |
| `inference.sh` | Bash wrapper script |
| `INFERENCE_GUIDE.md` | Comprehensive guide |

## Troubleshooting

**Issue: Command not found**
- Make sure you're in the `/workspaces/IndicTrans2` directory
- Run: `cd /workspaces/IndicTrans2`

**Issue: "No such file or directory"**
- Check input file exists: `ls -l input.txt`
- Check checkpoint path is correct

**Issue: Strange output**
- Verify language codes are correct
- Use `python3 inference_advanced.py --list-languages` to see all codes

## Next Steps

1. **Test with your data**: Prepare your input file and run a translation
2. **Experiment with language pairs**: Try different Indic language combinations
3. **Integrate into application**: Use the Python API in your code
4. **Process large files**: Use batch processing for efficiency

## More Information

- Full guide: [INFERENCE_GUIDE.md](INFERENCE_GUIDE.md)
- GitHub: https://github.com/AI4Bharat/IndicTrans2
- Paper: https://arxiv.org/abs/2305.16307
