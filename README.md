# estimate_tokens.py

This script calculates an **approximate token count** for one or more files using a simple tokenizer based on regular expressions. It's useful for estimating how many tokens a given input might consume when sent to language models like OpenAI's GPT.

---

## 📦 Requirements

- Python 3.6 or higher
- No external dependencies

---

## 🚀 Usage

```bash
python3 estimate_tokens.py path/to/file_or_directory [...]
```

You can pass one or more paths (files or directories). If a directory is given, it will be processed recursively.

### Examples:

```bash
# Count tokens in a single file
python3 estimate_tokens.py script.py

# Count tokens in multiple files
python3 estimate_tokens.py script.py README.md notes.txt

# Count tokens in all files within a directory
python3 estimate_tokens.py ./my_project/
```

---

## 📄 Sample Output

```
--- Approximate Token Count ---
      726 tokens - script.py
      760 tokens - README.md
-------------------------------
    1,486 tokens - TOTAL (2 file(s))
```

---

## 📊 Approximation Error Margin

The token count is an approximation and may differ from true tokenizers like OpenAI’s `tiktoken`. Here's a rough idea of the typical error margins observed:

| Content Type           | Approximate Error Margin |
|------------------------|--------------------------|
| Plain English Text     | ±1–3%                    |
| Code (Python, JS, PHP) | ±3–7%                    |
| Minified Code / JSON   | ±7–15%                   |
| Large Documents        | ±1–2% (stabilizes)       |

> ℹ️ These are empirical observations, not guarantees. Accuracy may vary depending on formatting and content type.

---

## ⚠️ Notes

- This is an approximation and **not a replacement** for actual tokenizers used by APIs like OpenAI's `tiktoken`.
- Binary or unreadable files will be skipped with a warning.
