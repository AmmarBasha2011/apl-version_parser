"""مولّد تلقائياً — مكتبة version_parser لـ APL.

مكتبة version_parser للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية version_parser، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

VERSION_PARSER_FUNCS = {
    "فيرسيون_بارسير_فيرسيون_فيرسيون": "version_parser.version.Version",
    "فيرسيون_بارسير_فيرسيون_فيرسيون_جلب_باتش_فيرسيون": "version_parser.version.Version.get_patch_version",
    "فيرسيون_بارسير_فيرسيون_فيرسيون_جلب_بويلد_فيرسيون": "version_parser.version.Version.get_build_version",
    "فيرسيون_بارسير_فيرسيون_فيرسيون_جلب_تيبيد_فيرسيون": "version_parser.version.Version.get_typed_version",
    "فيرسيون_بارسير_فيرسيون_فيرسيون_جلب_رقم": "version_parser.version.Version.get_number",
    "فيرسيون_بارسير_فيرسيون_فيرسيون_جلب_ماجور_فيرسيون": "version_parser.version.Version.get_major_version",
    "فيرسيون_بارسير_فيرسيون_فيرسيون_جلب_مينور_فيرسيون": "version_parser.version.Version.get_minor_version",
    "فيرسيون_بارسير_فيرسيون_فيرسيون_جلب_نوع": "version_parser.version.Version.get_type",
    "فيرسيون_بارسير_فيرسيون_فيرسيون_كومباتيبل_فيرسيون_ويث": "version_parser.version.Version.compatible_version_with",
    "فيرسيون_بارسير_فيرسيون_فيرسيون_نوع": "version_parser.version.VersionType",
}

VERSION_PARSER_CONSTS = {
}

IMPORT_MODULES = ['version_parser', 'version_parser.version']
IMPORT_CHECK = r"(?<![\w.])(?:version_parser)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

VERSION_PARSER_HELP = [
    "# version_parser - مكتبة version_parser للغة APL",
]

_VERSION_PARSER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _version_parser_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in VERSION_PARSER_CONSTS:
        return VERSION_PARSER_CONSTS[word]
    if word in VERSION_PARSER_FUNCS:
        return VERSION_PARSER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def VERSION_PARSER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _VERSION_PARSER_TOKEN.sub(_version_parser_replace, text)
