"""مولّد تلقائياً — مكتبة pymetrology لـ APL.

مكتبة pymetrology للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pymetrology، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYMETROLOGY_FUNCS = {
    "بيميترولوجي_ادك_تشاراكتيريز_نويس": "pymetrology.adc.characterize_noise",
    "بيميترولوجي_ادك_سين_فيت_ريبورت": "pymetrology.adc.SineFitReport",
    "بيميترولوجي_ادك_سين_فيت_ريبورت_سوماري": "pymetrology.adc.SineFitReport.summary",
    "بيميترولوجي_ادك_كوانتيزاتيون_ونسيرتينتي": "pymetrology.adc.quantization_uncertainty",
    "بيميترولوجي_ادك_كود_هيستوجرام": "pymetrology.adc.code_histogram",
    "بيميترولوجي_ادك_لسب": "pymetrology.adc.lsb",
    "بيميترولوجي_ادك_نويس_ريبورت": "pymetrology.adc.NoiseReport",
    "بيميترولوجي_ادك_نويس_ريبورت_سوماري": "pymetrology.adc.NoiseReport.summary",
    "بيميترولوجي_ادك_يفيكتيف_عينة_حجم": "pymetrology.adc.effective_sample_size",
    "بيميترولوجي_ادك_ينوب_سين": "pymetrology.adc.enob_sine",
}

PYMETROLOGY_CONSTS = {
}

IMPORT_MODULES = ['pymetrology', 'pymetrology.adc']
IMPORT_CHECK = r"(?<![\w.])(?:pymetrology)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYMETROLOGY_HELP = [
    "# pymetrology - مكتبة pymetrology للغة APL",
]

_PYMETROLOGY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pymetrology_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYMETROLOGY_CONSTS:
        return PYMETROLOGY_CONSTS[word]
    if word in PYMETROLOGY_FUNCS:
        return PYMETROLOGY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYMETROLOGY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYMETROLOGY_TOKEN.sub(_pymetrology_replace, text)
