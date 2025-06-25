import sys
import argparse
import os
import re

# Regex to find sequences of word characters, whitespace, or single non-word/space characters.
# This pattern effectively approximates how a real tokenizer splits text and code.
TOKEN_PATTERN = re.compile(r'\w+|\s+|[^\w\s]')

def count_tokens_approximate(content):
    """Returns the approximate number of tokens in a string using regex."""
    return len(TOKEN_PATTERN.findall(content))

def process_file(filepath):
    """Reads a file and returns its token count and content."""
    try:
        with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
            content = f.read()
            token_count = count_tokens_approximate(content)
            return token_count
    except Exception as e:
        print(f"Error reading file {filepath}: {e}", file=sys.stderr)
        return 0

def main():
    """Main script function."""
    parser = argparse.ArgumentParser(
        description="Calculates the approximate number of tokens in one or more files.",
        formatter_class=argparse.RawTextHelpFormatter
    )
    parser.add_argument(
        'paths',
        nargs='+',
        help='Path to a file or directory to be analyzed.'
    )
    
    args = parser.parse_args()

    total_tokens = 0
    total_files_processed = 0
    
    files_to_process = []
    for path in args.paths:
        if os.path.isfile(path):
            files_to_process.append(path)
        elif os.path.isdir(path):
            for root, _, files in os.walk(path):
                for name in files:
                    files_to_process.append(os.path.join(root, name))
        else:
            print(f"Warning: Path '{path}' is not a valid file or directory and will be ignored.", file=sys.stderr)

    if not files_to_process:
        print("No files found to process.")
        return

    print("--- Approximate Token Count ---")
    for filepath in files_to_process:
        num_tokens = process_file(filepath)
        if num_tokens > 0:
            print(f"{num_tokens:>7,} tokens - {filepath}")
            total_tokens += num_tokens
            total_files_processed += 1
    
    print("-" * 35)
    print(f"{total_tokens:>7,} tokens - TOTAL ({total_files_processed} file(s))")

if __name__ == "__main__":
    main()