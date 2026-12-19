"""Harmless synthetic expression evaluator containing an intentionally unsafe eval()."""

def evaluate_discount_formula(user_formula: str, subtotal: float) -> float:
    # INTENTIONAL TEST FINDING: Unsafe eval() allows arbitrary expression execution.
    # Safe replacement: ast.literal_eval() or an explicit allowlisted operator parser.
    context = {"subtotal": subtotal}
    return float(eval(user_formula, {"__builtins__": {}}, context))

