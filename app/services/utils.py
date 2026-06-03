
from app.constants import CATEGORY_LABELS


def category_label(code: str) -> str:
    return CATEGORY_LABELS.get(code, code)
