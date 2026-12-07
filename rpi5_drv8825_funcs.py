"""مولّد تلقائياً — مكتبة rpi5_drv8825 لـ APL.

مكتبة RPI5_DRV8825 للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية RPI5_DRV8825، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

RPI5_DRV8825_FUNCS = {
    "RPI5_درف825_درف825": "RPI5_DRV8825.DRV8825",
    "RPI5_درف825_درف825_إيقاف": "RPI5_DRV8825.DRV8825.Stop",
    "RPI5_درف825_درف825_تورن_ستيب": "RPI5_DRV8825.DRV8825.TurnStep",
    "RPI5_درف825_درف825_ديجيتال_اقرأ": "RPI5_DRV8825.DRV8825.digital_read",
    "RPI5_درف825_درف825_ديجيتال_اكتب": "RPI5_DRV8825.DRV8825.digital_write",
    "RPI5_درف825_درف825_سيتوب_جبيو": "RPI5_DRV8825.DRV8825.setup_gpio",
    "RPI5_درف825_درف825_ضبط_ميكرو_ستيب": "RPI5_DRV8825.DRV8825.SetMicroStep",
    "RPI5_درف825_درف825_كلينوب": "RPI5_DRV8825.DRV8825.cleanup",
}

RPI5_DRV8825_CONSTS = {
}

IMPORT_MODULES = ['RPI5_DRV8825']
IMPORT_CHECK = r"(?<![\w.])(?:RPI5_DRV8825)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

RPI5_DRV8825_HELP = [
    "# rpi5_drv8825 - مكتبة RPI5_DRV8825 للغة APL",
]

_RPI5_DRV8825_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _rpi5_drv8825_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in RPI5_DRV8825_CONSTS:
        return RPI5_DRV8825_CONSTS[word]
    if word in RPI5_DRV8825_FUNCS:
        return RPI5_DRV8825_FUNCS[word] + (open_paren or "")
    return match.group(0)


def RPI5_DRV8825_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _RPI5_DRV8825_TOKEN.sub(_rpi5_drv8825_replace, text)
