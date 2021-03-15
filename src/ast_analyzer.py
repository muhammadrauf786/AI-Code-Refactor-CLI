"""
Day 016 - AI Code Refactor CLI
src/ast_analyzer.py

Parses Python AST to detect complex functions.
"""

import ast
from dataclasses import dataclass
from typing import List

@dataclass
class FunctionInfo:
    name: str
    lineno: int
    end_lineno: int
    complexity: int
    
class ComplexityVisitor(ast.NodeVisitor):
    def __init__(self):
        self.functions: List[FunctionInfo] = []
        
    def visit_FunctionDef(self, node: ast.FunctionDef):
        # Calculate naive cyclomatic complexity (branches + loops + comprehensions + 1)
        complexity = 1
        for child in ast.walk(node):
            if isinstance(child, (ast.If, ast.IfExp, ast.For, ast.While, ast.Try, ast.ExceptHandler, ast.With, ast.comprehension)):
                complexity += 1
            elif isinstance(child, ast.BoolOp):
                complexity += len(child.values) - 1
                
        self.functions.append(
            FunctionInfo(
                name=node.name,
                lineno=node.lineno,
                end_lineno=node.end_lineno,
                complexity=complexity
            )
        )
        self.generic_visit(node)

def analyze_file(file_path: str) -> List[FunctionInfo]:
    with open(file_path, "r", encoding="utf-8") as f:
        source = f.read()
        
    tree = ast.parse(source)
    visitor = ComplexityVisitor()
    visitor.visit(tree)
    
    # Return sorted by complexity descending
    return sorted(visitor.functions, key=lambda x: x.complexity, reverse=True)
