"""مولّد تلقائياً — مكتبة freesasa لـ APL.

مكتبة freesasa للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية freesasa، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FREESASA_FUNCS = {
    "فريساسا_باراميتيرس": "freesasa.Parameters",
    "فريساسا_باراميتيرس_الجوريثم": "freesasa.Parameters.algorithm",
    "فريساسا_باراميتيرس_بروب_راديوس": "freesasa.Parameters.probeRadius",
    "فريساسا_باراميتيرس_ضبط_N_بوينتس": "freesasa.Parameters.setNPoints",
    "فريساسا_باراميتيرس_ضبط_N_ثريدس": "freesasa.Parameters.setNThreads",
    "فريساسا_باراميتيرس_ضبط_N_سليسيس": "freesasa.Parameters.setNSlices",
    "فريساسا_باراميتيرس_ضبط_الجوريثم": "freesasa.Parameters.setAlgorithm",
    "فريساسا_باراميتيرس_ضبط_بروب_راديوس": "freesasa.Parameters.setProbeRadius",
    "فريساسا_باراميتيرس_ن_بوينتس": "freesasa.Parameters.nPoints",
    "فريساسا_باراميتيرس_ن_ثريدس": "freesasa.Parameters.nThreads",
    "فريساسا_باراميتيرس_ن_سليسيس": "freesasa.Parameters.nSlices",
    "فريساسا_ريسيدوي_اري": "freesasa.ResidueArea",
    "فريساسا_ستروكتور": "freesasa.Structure",
    "فريساسا_ستروكتور_أضف_اتوم": "freesasa.Structure.addAtom",
    "فريساسا_ستروكتور_أضف_اتومس": "freesasa.Structure.addAtoms",
    "فريساسا_ستروكتور_اتوم_اسم": "freesasa.Structure.atomName",
    "فريساسا_ستروكتور_راديوس": "freesasa.Structure.radius",
    "فريساسا_ستروكتور_ريسيدوي_اسم": "freesasa.Structure.residueName",
    "فريساسا_ستروكتور_ريسيدوي_رقم": "freesasa.Structure.residueNumber",
    "فريساسا_ستروكتور_سلسلة_لابيل": "freesasa.Structure.chainLabel",
    "فريساسا_ستروكتور_ضبط_رادي": "freesasa.Structure.setRadii",
    "فريساسا_ستروكتور_ضبط_رادي_ويث_كلاسيفير": "freesasa.Structure.setRadiiWithClassifier",
    "فريساسا_ستروكتور_ضبط_راديوس": "freesasa.Structure.setRadius",
    "فريساسا_ستروكتور_كورد": "freesasa.Structure.coord",
    "فريساسا_ستروكتور_ن_اتومس": "freesasa.Structure.nAtoms",
    "فريساسا_كلاسيفير": "freesasa.Classifier",
    "فريساسا_كلاسيفير_جلب_ستاندارد_كلاسيفير": "freesasa.Classifier.getStandardClassifier",
    "فريساسا_كلاسيفير_راديوس": "freesasa.Classifier.radius",
    "فريساسا_كلاسيفير_كلاسيفي": "freesasa.Classifier.classify",
    "فريساسا_نتيجة": "freesasa.Result",
    "فريساسا_نتيجة_إجمالي_اري": "freesasa.Result.totalArea",
    "فريساسا_نتيجة_اتوم_اري": "freesasa.Result.atomArea",
    "فريساسا_نتيجة_اكتب_بدب": "freesasa.Result.write_pdb",
    "فريساسا_نتيجة_ريسيدوي_اريس": "freesasa.Result.residueAreas",
    "فريساسا_نتيجة_ن_اتومس": "freesasa.Result.nAtoms",
}

FREESASA_CONSTS = {
}

IMPORT_MODULES = ['freesasa']
IMPORT_CHECK = r"(?<![\w.])(?:freesasa)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FREESASA_HELP = [
    "# freesasa - مكتبة freesasa للغة APL",
]

_FREESASA_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _freesasa_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FREESASA_CONSTS:
        return FREESASA_CONSTS[word]
    if word in FREESASA_FUNCS:
        return FREESASA_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FREESASA_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FREESASA_TOKEN.sub(_freesasa_replace, text)
