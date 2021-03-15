"""
Day 016 - AI Code Refactor CLI
src/ai_refactor.py

Sends a target function to OpenAI and requests a refactored version.
"""

import os
import sys
import openai
from dotenv import load_dotenv

load_dotenv()

def refactor_code(source_code: str) -> str:
    """Uses OpenAI to refactor the provided source code to reduce complexity."""
    key = os.getenv("OPENAI_API_KEY")
    if not key:
        print("Error: OPENAI_API_KEY not set in environment.")
        sys.exit(1)
        
    client = openai.OpenAI(api_key=key)
    
    system_prompt = (
        "You are an expert Python developer. Refactor the provided function to reduce its cyclomatic "
        "complexity. Make it cleaner and more pythonic without changing its core behavior.\n"
        "Rules:\n"
        "1. Return ONLY the raw Python code for the function.\n"
        "2. Do not include markdown blocks like ```python\n"
        "3. Preserve the original function name and signature if possible."
    )
    
    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": source_code}
            ],
            temperature=0.2,
            max_tokens=1500
        )
        
        result = response.choices[0].message.content.strip()
        
        # Cleanup potential markdown
        if result.startswith("```python"):
            result = result[9:]
        if result.startswith("```"):
            result = result[3:]
        if result.endswith("```"):
            result = result[:-3]
            
        return result.strip()
        
    except Exception as e:
        print(f"Error calling OpenAI API: {e}")
        sys.exit(1)
