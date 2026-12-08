"""مولّد تلقائياً — مكتبة protect_my_dir لـ APL.

مكتبة protect_my_dir للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية protect_my_dir، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PROTECT_MY_DIR_FUNCS = {
    "بروتيكت_مي_دير_مين_ديريف_مفتاح": "protect_my_dir.main.derive_key",
    "بروتيكت_مي_دير_مين_ديكريبت_ديريكتوري": "protect_my_dir.main.decrypt_directory",
    "بروتيكت_مي_دير_مين_ديكريبت_ملف": "protect_my_dir.main.decrypt_file",
    "بروتيكت_مي_دير_مين_مين": "protect_my_dir.main.main",
    "بروتيكت_مي_دير_مين_ينكريبت_ديريكتوري": "protect_my_dir.main.encrypt_directory",
    "بروتيكت_مي_دير_مين_ينكريبت_ملف": "protect_my_dir.main.encrypt_file",
}

PROTECT_MY_DIR_CONSTS = {
}

IMPORT_MODULES = ['protect_my_dir', 'protect_my_dir.main']
IMPORT_CHECK = r"(?<![\w.])(?:protect_my_dir)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PROTECT_MY_DIR_HELP = [
    "# protect_my_dir - مكتبة protect_my_dir للغة APL",
]

_PROTECT_MY_DIR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _protect_my_dir_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PROTECT_MY_DIR_CONSTS:
        return PROTECT_MY_DIR_CONSTS[word]
    if word in PROTECT_MY_DIR_FUNCS:
        return PROTECT_MY_DIR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PROTECT_MY_DIR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PROTECT_MY_DIR_TOKEN.sub(_protect_my_dir_replace, text)
