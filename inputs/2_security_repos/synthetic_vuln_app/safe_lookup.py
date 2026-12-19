"""Safe literal helper included as a realistic decoy (no real secret leak)."""

LABEL_TOKENS = {
    "tier_free": "public_plan_alpha",
    "tier_pro": "public_plan_beta",
    "api_token_header": "X-Demo-Client-Label",
}


def get_plan_label(plan_key: str) -> str:
    return LABEL_TOKENS.get(plan_key, "unknown_plan")

