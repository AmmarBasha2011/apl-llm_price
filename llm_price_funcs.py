"""مولّد تلقائياً — مكتبة llm_price لـ APL.

مكتبة llm_price للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية llm_price، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LLM_PRICE_FUNCS = {
    "لم_بريك_أنواع_توكين_بريك": "llm_price.types.TokenPrice",
    "لم_بريك_أنواع_توكين_وساج": "llm_price.types.TokenUsage",
    "لم_بريك_أنواع_موني": "llm_price.types.Money",
    "لم_بريك_بريسينج_كوست_بريكدون": "llm_price.pricing.CostBreakdown",
    "لم_بريك_بريسينج_كوست_فروم_توكينس": "llm_price.pricing.cost_from_tokens",
    "لم_بريك_بريسينج_كوست_فروم_نص": "llm_price.pricing.cost_from_text",
    "لم_بريك_بريسينج_مجموع_كوست": "llm_price.pricing.sum_cost",
    "لم_بريك_بيانات_جلب_موديل_معلومات": "llm_price.data.get_model_info",
    "لم_بريك_بيانات_قائمة_موديلس": "llm_price.data.list_models",
    "لم_بريك_بيانات_موديل_معلومات": "llm_price.data.ModelInfo",
    "لم_بريك_توكينس_يستيمات_توكينس": "llm_price.tokens.estimate_tokens",
    "لم_بريك_كلي_كوست": "llm_price.cli.cost",
    "لم_بريك_كلي_مجموع": "llm_price.cli.sum",
    "لم_بريك_كلي_موديلس": "llm_price.cli.models",
    "لم_بريك_كورينسي_جلب_فكس_معدل": "llm_price.currency.get_fx_rate",
    "لم_بريك_كورينسي_جلب_فكس_وسد_إلى_ينر": "llm_price.currency.get_fx_usd_to_inr",
    "لم_بريك_كورينسي_فكس_معدل_ذاكرة_مؤقتة": "llm_price.currency.FxRateCache",
    "لم_بريك_كورينسي_كونفيرت_موني": "llm_price.currency.convert_money",
}

LLM_PRICE_CONSTS = {
}

IMPORT_MODULES = ['llm_price', 'llm_price.cli', 'llm_price.currency', 'llm_price.data', 'llm_price.pricing', 'llm_price.tokens', 'llm_price.types']
IMPORT_CHECK = r"(?<![\w.])(?:llm_price)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LLM_PRICE_HELP = [
    "# llm_price - مكتبة llm_price للغة APL",
]

_LLM_PRICE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _llm_price_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LLM_PRICE_CONSTS:
        return LLM_PRICE_CONSTS[word]
    if word in LLM_PRICE_FUNCS:
        return LLM_PRICE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LLM_PRICE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LLM_PRICE_TOKEN.sub(_llm_price_replace, text)
