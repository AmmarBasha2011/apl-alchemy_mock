"""مولّد تلقائياً — مكتبة alchemy_mock لـ APL.

مكتبة alchemy_mock للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية alchemy_mock، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ALCHEMY_MOCK_FUNCS = {
    "التشيمي_موك_كومباريسون_بريتي_يكسبريسيون": "alchemy_mock.comparison.PrettyExpression",
    "التشيمي_موك_كومباريسون_يكسبريسيون_ماتشير": "alchemy_mock.comparison.ExpressionMatcher",
    "التشيمي_موك_موكينج_التشيمي_ماجيك_موك": "alchemy_mock.mocking.AlchemyMagicMock",
    "التشيمي_موك_موكينج_التشيمي_ماجيك_موك_اسيرت_أي_استدعاء": "alchemy_mock.mocking.AlchemyMagicMock.assert_any_call",
    "التشيمي_موك_موكينج_التشيمي_ماجيك_موك_اسيرت_كاليد_ويث": "alchemy_mock.mocking.AlchemyMagicMock.assert_called_with",
    "التشيمي_موك_موكينج_التشيمي_ماجيك_موك_اسيرت_يملك_كالس": "alchemy_mock.mocking.AlchemyMagicMock.assert_has_calls",
    "التشيمي_موك_موكينج_سقلالتشيمي_استدعاء": "alchemy_mock.mocking.sqlalchemy_call",
    "التشيمي_موك_موكينج_ونورديريد_استدعاء": "alchemy_mock.mocking.UnorderedCall",
    "التشيمي_موك_موكينج_ونورديريد_صف": "alchemy_mock.mocking.UnorderedTuple",
    "التشيمي_موك_موكينج_ونيفيد_التشيمي_ماجيك_موك": "alchemy_mock.mocking.UnifiedAlchemyMagicMock",
    "التشيمي_موك_وتيلس_انسخ_اند_حدّث": "alchemy_mock.utils.copy_and_update",
    "التشيمي_موك_وتيلس_بويلد_يدينتيتي_طبّق": "alchemy_mock.utils.build_identity_map",
    "التشيمي_موك_وتيلس_ريسير": "alchemy_mock.utils.raiser",
    "التشيمي_موك_وتيلس_سيتاتر_تمب": "alchemy_mock.utils.setattr_tmp",
    "التشيمي_موك_وتيلس_طابق_نوع": "alchemy_mock.utils.match_type",
    "التشيمي_موك_وتيلس_ينديكسوف": "alchemy_mock.utils.indexof",
    "التشيمي_موك_ونيتيستس_التشيمي_ونيتيست_ميكسين": "alchemy_mock.unittests.AlchemyUnittestMixin",
    "التشيمي_موك_ونيتيستس_التشيمي_ونيتيست_ميكسين_اسيرت_SQL_التشيمي_يكسبريسيون_يكوال": "alchemy_mock.unittests.AlchemyUnittestMixin.assertSQLAlchemyExpressionEqual",
}

ALCHEMY_MOCK_CONSTS = {
}

IMPORT_MODULES = ['alchemy_mock', 'alchemy_mock.comparison', 'alchemy_mock.mocking', 'alchemy_mock.unittests', 'alchemy_mock.utils']
IMPORT_CHECK = r"(?<![\w.])(?:alchemy_mock)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ALCHEMY_MOCK_HELP = [
    "# alchemy_mock - مكتبة alchemy_mock للغة APL",
]

_ALCHEMY_MOCK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _alchemy_mock_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ALCHEMY_MOCK_CONSTS:
        return ALCHEMY_MOCK_CONSTS[word]
    if word in ALCHEMY_MOCK_FUNCS:
        return ALCHEMY_MOCK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ALCHEMY_MOCK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ALCHEMY_MOCK_TOKEN.sub(_alchemy_mock_replace, text)
