import ast
import operator

# Безопасные операции
OPS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Pow: operator.pow,
}

def safe_eval(node):
    if isinstance(node, ast.Num):
        return node.n
    elif isinstance(node, ast.BinOp):
        return OPS[type(node.op)](safe_eval(node.left), safe_eval(node.right))
    elif isinstance(node, ast.UnaryOp):
        return -safe_eval(node.operand)
    else:
        raise TypeError(f"Операция не поддерживается: {type(node)}")

def calculate(expression: str):
    try:
        return safe_eval(ast.parse(expression, mode='eval').body)
    except Exception as e:
        raise ValueError(f"Ошибка вычисления: {e}")