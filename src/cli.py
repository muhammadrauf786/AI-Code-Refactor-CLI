"""
Day 016 - AI Code Refactor CLI
src/cli.py

CLI entry point tying AST parsing, AI refactoring, diff generation, and file application.
"""

import sys
import shutil
import argparse
import difflib
from pathlib import Path
import colorama

from .ast_analyzer import analyze_file
from .ai_refactor import refactor_code

colorama.init(autoreset=True)

def print_diff(original: str, refactored: str):
    """Prints a colorized diff using difflib and colorama."""
    orig_lines = original.splitlines()
    ref_lines = refactored.splitlines()
    
    diff = difflib.unified_diff(orig_lines, ref_lines, lineterm="", fromfile="Original", tofile="Refactored")
    
    print("\n" + "="*50)
    for line in diff:
        if line.startswith("+") and not line.startswith("+++"):
            print(colorama.Fore.GREEN + line)
        elif line.startswith("-") and not line.startswith("---"):
            print(colorama.Fore.RED + line)
        elif line.startswith("@"):
            print(colorama.Fore.CYAN + line)
        else:
            print(line)
    print("="*50 + "\n")

def main():
    parser = argparse.ArgumentParser(description="AI Code Refactor CLI")
    parser.add_argument("file", type=Path, help="Target Python file to analyze and refactor.")
    parser.add_argument("--threshold", type=int, default=5, help="Minimum complexity threshold to target (default: 5).")
    
    args = parser.parse_args()
    
    if not args.file.exists():
        print(f"❌ File not found: {args.file}")
        sys.exit(1)
        
    print(f"🔍 Analyzing {args.file} for complex functions...")
    functions = analyze_file(str(args.file))
    
    complex_funcs = [f for f in functions if f.complexity >= args.threshold]
    
    if not complex_funcs:
        print("✅ No complex functions found above the threshold. Your code is clean!")
        sys.exit(0)
        
    target_func = complex_funcs[0]
    print(f"⚠️ Found complex function: '{target_func.name}' (Complexity: {target_func.complexity})")
    print("🤖 Sending to AI for refactoring...")
    
    source_lines = args.file.read_text(encoding="utf-8").splitlines()
    
    # Extract the function source
    start_idx = target_func.lineno - 1
    end_idx = target_func.end_lineno
    func_source = "\n".join(source_lines[start_idx:end_idx])
    
    refactored_func = refactor_code(func_source)
    
    print_diff(func_source, refactored_func)
    
    print("⚠️ WARNING: AI can alter logic. Ensure you have unit tests!")
    choice = input("Do you want to apply this refactor? (y/N): ")
    
    if choice.lower() == 'y':
        # Create backup
        backup_path = args.file.with_suffix(args.file.suffix + ".bak")
        shutil.copy2(args.file, backup_path)
        print(f"🔒 Backup created at {backup_path}")
        
        # Replace lines in original file
        new_source_lines = source_lines[:start_idx] + refactored_func.splitlines() + source_lines[end_idx:]
        args.file.write_text("\n".join(new_source_lines), encoding="utf-8")
        print("✅ Refactor applied successfully.")
    else:
        print("❌ Canceled. No changes made.")

if __name__ == "__main__":
    main()
