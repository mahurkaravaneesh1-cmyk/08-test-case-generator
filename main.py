import argparse
from pathlib import Path
from provider import chat

def main():
    p=argparse.ArgumentParser(description="Generate test cases from source code")
    p.add_argument("file"); p.add_argument("--output",default="TEST_PLAN.md")
    a=p.parse_args(); f=Path(a.file)
    if not f.is_file(): raise SystemExit(f"File not found: {f}")
    if f.stat().st_size>50000: raise SystemExit("Source file too large (limit 50 KB).")
    code=f.read_text(encoding="utf-8",errors="replace")
    prompt=f"""Analyze this source file and produce a test plan in Markdown.
Include: behaviors inferred from code, normal cases, boundary cases, invalid inputs,
failure paths, security considerations where relevant, and example pytest tests only
when the language is Python. Do not claim tests have been executed.

FILE: {f.name}
SOURCE:
```{f.suffix.lstrip('.')}
{code}
```"""
    try:
        result=chat([{"role":"user","content":prompt}],"You are a test engineer. Derive cases from code and state assumptions.",0.2)
        Path(a.output).write_text(result+"\n",encoding="utf-8")
        print(result); print("\nSaved:",a.output)
    except RuntimeError as e: raise SystemExit(str(e))
if __name__=="__main__": main()
