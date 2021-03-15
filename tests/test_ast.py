import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from ast_analyzer import analyze_file

def test_ast_complexity(tmp_path):
    code = """
def simple():
    pass

def complex_func():
    if True:
        for i in range(5):
            if i % 2 == 0:
                print(i)
    return
"""
    test_file = tmp_path / "test_code.py"
    test_file.write_text(code)
    
    funcs = analyze_file(str(test_file))
    
    assert len(funcs) == 2
    
    # Sort order is highest complexity first
    assert funcs[0].name == "complex_func"
    assert funcs[0].complexity > 1
    
    assert funcs[1].name == "simple"
    assert funcs[1].complexity == 1
