"""مولّد تلقائياً — مكتبة tempcache لـ APL.

مكتبة tempcache للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية tempcache، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TEMPCACHE_FUNCS = {
    "تيمبكاتش_كاتشينج_تيمب_ذاكرة_مؤقتة": "tempcache.caching.TempCache",
    "تيمبكاتش_كاتشينج_تيمب_ذاكرة_مؤقتة_امسح_عناصر": "tempcache.caching.TempCache.clear_items",
    "تيمبكاتش_كاتشينج_تيمب_ذاكرة_مؤقتة_تاسك_ديجيست": "tempcache.caching.TempCache.task_digest",
    "تيمبكاتش_كاتشينج_تيمب_ذاكرة_مؤقتة_تري_حمّل": "tempcache.caching.TempCache.try_load",
    "تيمبكاتش_كاتشينج_تيمب_ذاكرة_مؤقتة_تري_ساف": "tempcache.caching.TempCache.try_save",
    "تيمبكاتش_كاتشينج_تيمب_ذاكرة_مؤقتة_ديجيست_مسار": "tempcache.caching.TempCache.digest_path",
    "تيمبكاتش_كاتشينج_تيمب_ذاكرة_مؤقتة_ذاكرة_مؤقتة_نتيجة": "tempcache.caching.TempCache.cache_result",
    "تيمبكاتش_كاتشينج_تيمب_ذاكرة_مؤقتة_عناصر": "tempcache.caching.TempCache.items",
    "تيمبكاتش_كاتشينج_تيمب_ذاكرة_مؤقتة_مفتاح_ديجيست": "tempcache.caching.TempCache.key_digest",
    "تيمبكاتش_كاتشينج_تيمب_ذاكرة_مؤقتة_وراب": "tempcache.caching.TempCache.wrap",
}

TEMPCACHE_CONSTS = {
    "تيمبكاتش_كاتشينج_FILE_باتيرن": "tempcache.caching.FILE_PATTERN",
    "تيمبكاتش_كاتشينج_افتراضي_MAX_AGE": "tempcache.caching.DEFAULT_MAX_AGE",
    "تيمبكاتش_كاتشينج_افتراضي_NAME": "tempcache.caching.DEFAULT_NAME",
}

IMPORT_MODULES = ['tempcache', 'tempcache.caching']
IMPORT_CHECK = r"(?<![\w.])(?:tempcache)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TEMPCACHE_HELP = [
    "# tempcache - مكتبة tempcache للغة APL",
]

_TEMPCACHE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _tempcache_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TEMPCACHE_CONSTS:
        return TEMPCACHE_CONSTS[word]
    if word in TEMPCACHE_FUNCS:
        return TEMPCACHE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TEMPCACHE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TEMPCACHE_TOKEN.sub(_tempcache_replace, text)
