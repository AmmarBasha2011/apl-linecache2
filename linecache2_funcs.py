"""مولّد تلقائياً — مكتبة linecache2 لـ APL.

مكتبة linecache2 للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية linecache2، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LINECACHE2_FUNCS = {
    "لينيكاتش_2_تشيكاتش": "linecache2.checkcache",
    "لينيكاتش_2_جيتلين": "linecache2.getline",
    "لينيكاتش_2_جيتلينيس": "linecache2.getlines",
    "لينيكاتش_2_كليركاتش": "linecache2.clearcache",
    "لينيكاتش_2_لازيكاتش": "linecache2.lazycache",
    "لينيكاتش_2_وبداتيكاتش": "linecache2.updatecache",
}

LINECACHE2_CONSTS = {
    "لينيكاتش_2_BOM_UTF8": "linecache2.BOM_UTF8",
}

IMPORT_MODULES = ['linecache2']
IMPORT_CHECK = r"(?<![\w.])(?:linecache2)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LINECACHE2_HELP = [
    "# linecache2 - مكتبة linecache2 للغة APL",
]

_LINECACHE2_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _linecache2_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LINECACHE2_CONSTS:
        return LINECACHE2_CONSTS[word]
    if word in LINECACHE2_FUNCS:
        return LINECACHE2_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LINECACHE2_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LINECACHE2_TOKEN.sub(_linecache2_replace, text)
