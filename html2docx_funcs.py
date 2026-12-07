"""مولّد تلقائياً — مكتبة html2docx لـ APL.

مكتبة html2docx للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية html2docx، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

HTML2DOCX_FUNCS = {
    "هتمل_2_دوكس_هتمل_2_دوكس": "html2docx.html2docx",
    "هتمل_2_دوكس_يماج_حمّل_يكستيرنال_يماج": "html2docx.image.load_external_image",
    "هتمل_2_دوكس_يماج_حمّل_يماج": "html2docx.image.load_image",
    "هتمل_2_دوكس_يماج_حمّل_ينلين_يماج": "html2docx.image.load_inline_image",
    "هتمل_2_دوكس_يماج_ماك_يماج": "html2docx.image.make_image",
    "هتمل_2_دوكس_يماج_يماج_حجم": "html2docx.image.image_size",
}

HTML2DOCX_CONSTS = {
    "هتمل_2_دوكس_يماج_MAX_IMAGE_SIZE": "html2docx.image.MAX_IMAGE_SIZE",
    "هتمل_2_دوكس_يماج_RFC_2397_باسي64": "html2docx.image.RFC_2397_BASE64",
    "هتمل_2_دوكس_يماج_افتراضي_DPI": "html2docx.image.DEFAULT_DPI",
    "هتمل_2_دوكس_يماج_وسابل_WIDTH": "html2docx.image.USABLE_WIDTH",
    "هتمل_2_دوكس_يماج_وسابل_هيغت": "html2docx.image.USABLE_HEIGHT",
}

IMPORT_MODULES = ['html2docx', 'html2docx.html2docx', 'html2docx.image']
IMPORT_CHECK = r"(?<![\w.])(?:html2docx)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

HTML2DOCX_HELP = [
    "# html2docx - مكتبة html2docx للغة APL",
]

_HTML2DOCX_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _html2docx_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in HTML2DOCX_CONSTS:
        return HTML2DOCX_CONSTS[word]
    if word in HTML2DOCX_FUNCS:
        return HTML2DOCX_FUNCS[word] + (open_paren or "")
    return match.group(0)


def HTML2DOCX_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _HTML2DOCX_TOKEN.sub(_html2docx_replace, text)
