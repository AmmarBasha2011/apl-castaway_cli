"""مولّد تلقائياً — مكتبة castaway_cli لـ APL.

مكتبة castAway للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية castAway، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CASTAWAY_CLI_FUNCS = {
    "كاست_اوي_دب_DB": "castAway.db.DB",
    "كاست_اوي_دب_DB_أضف_فيد": "castAway.db.DB.add_feed",
    "كاست_اوي_دب_DB_أغلق": "castAway.db.DB.close",
    "كاست_اوي_دب_DB_احذف_فيد": "castAway.db.DB.delete_feed",
    "كاست_اوي_دب_DB_فيتش_فيد_حسب_يد": "castAway.db.DB.fetch_feed_by_id",
    "كاست_اوي_دب_DB_فيتش_فيدس": "castAway.db.DB.fetch_feeds",
    "كاست_اوي_كور_هتملبراسير": "castAway.core.htmlpraser",
}

CASTAWAY_CLI_CONSTS = {
}

IMPORT_MODULES = ['castAway', 'castAway.core', 'castAway.db']
IMPORT_CHECK = r"(?<![\w.])(?:castAway)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CASTAWAY_CLI_HELP = [
    "# castaway_cli - مكتبة castAway للغة APL",
]

_CASTAWAY_CLI_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _castaway_cli_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CASTAWAY_CLI_CONSTS:
        return CASTAWAY_CLI_CONSTS[word]
    if word in CASTAWAY_CLI_FUNCS:
        return CASTAWAY_CLI_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CASTAWAY_CLI_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CASTAWAY_CLI_TOKEN.sub(_castaway_cli_replace, text)
