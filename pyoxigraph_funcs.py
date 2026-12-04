"""مولّد تلقائياً — مكتبة pyoxigraph لـ APL.

مكتبة pyoxigraph للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pyoxigraph، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYOXIGRAPH_FUNCS = {
    "بيوكسيجراف_أساس_ديريكتيون": "pyoxigraph.BaseDirection",
    "بيوكسيجراف_افتراضي_جراف": "pyoxigraph.DefaultGraph",
    "بيوكسيجراف_بلانك_نود": "pyoxigraph.BlankNode",
    "بيوكسيجراف_بيوكسيجراف_بارس": "pyoxigraph.pyoxigraph.parse",
    "بيوكسيجراف_بيوكسيجراف_بارس_كويري_ريسولتس": "pyoxigraph.pyoxigraph.parse_query_results",
    "بيوكسيجراف_بيوكسيجراف_سيرياليز": "pyoxigraph.pyoxigraph.serialize",
    "بيوكسيجراف_تريبل": "pyoxigraph.Triple",
    "بيوكسيجراف_داتاسيت": "pyoxigraph.Dataset",
    "بيوكسيجراف_داتاسيت_أضف": "pyoxigraph.Dataset.add",
    "بيوكسيجراف_داتاسيت_احذف": "pyoxigraph.Dataset.remove",
    "بيوكسيجراف_داتاسيت_امسح": "pyoxigraph.Dataset.clear",
    "بيوكسيجراف_داتاسيت_تجاهل": "pyoxigraph.Dataset.discard",
    "بيوكسيجراف_داتاسيت_كانونيكاليز": "pyoxigraph.Dataset.canonicalize",
    "بيوكسيجراف_داتاسيت_كوادس_فور_جراف_اسم": "pyoxigraph.Dataset.quads_for_graph_name",
    "بيوكسيجراف_داتاسيت_كوادس_فور_سوبجيكت": "pyoxigraph.Dataset.quads_for_subject",
    "بيوكسيجراف_داتاسيت_كوادس_فور_محمول": "pyoxigraph.Dataset.quads_for_predicate",
    "بيوكسيجراف_داتاسيت_كوادس_فور_وبجيكت": "pyoxigraph.Dataset.quads_for_object",
    "بيوكسيجراف_ردف_فورمات": "pyoxigraph.RdfFormat",
    "بيوكسيجراف_ردف_فورمات_فروم_ميديا_نوع": "pyoxigraph.RdfFormat.from_media_type",
    "بيوكسيجراف_ردف_فورمات_فروم_يكستينسيون": "pyoxigraph.RdfFormat.from_extension",
    "بيوكسيجراف_ستور": "pyoxigraph.Store",
    "بيوكسيجراف_ستور_أضف": "pyoxigraph.Store.add",
    "بيوكسيجراف_ستور_أضف_جراف": "pyoxigraph.Store.add_graph",
    "بيوكسيجراف_ستور_احذف": "pyoxigraph.Store.remove",
    "بيوكسيجراف_ستور_احذف_جراف": "pyoxigraph.Store.remove_graph",
    "بيوكسيجراف_ستور_اقرأ_فقط": "pyoxigraph.Store.read_only",
    "بيوكسيجراف_ستور_امسح": "pyoxigraph.Store.clear",
    "بيوكسيجراف_ستور_امسح_جراف": "pyoxigraph.Store.clear_graph",
    "بيوكسيجراف_ستور_باكوب": "pyoxigraph.Store.backup",
    "بيوكسيجراف_ستور_بولك_حمّل": "pyoxigraph.Store.bulk_load",
    "بيوكسيجراف_ستور_بولك_مدّد": "pyoxigraph.Store.bulk_extend",
    "بيوكسيجراف_ستور_حدّث": "pyoxigraph.Store.update",
    "بيوكسيجراف_ستور_حمّل": "pyoxigraph.Store.load",
    "بيوكسيجراف_ستور_فرّغ": "pyoxigraph.Store.dump",
    "بيوكسيجراف_ستور_فلوش": "pyoxigraph.Store.flush",
    "بيوكسيجراف_ستور_كوادس_فور_باتيرن": "pyoxigraph.Store.quads_for_pattern",
    "بيوكسيجراف_ستور_كويري": "pyoxigraph.Store.query",
    "بيوكسيجراف_ستور_مدّد": "pyoxigraph.Store.extend",
    "بيوكسيجراف_ستور_ناميد_جرافس": "pyoxigraph.Store.named_graphs",
    "بيوكسيجراف_ستور_وبتيميز": "pyoxigraph.Store.optimize",
    "بيوكسيجراف_ستور_يحتوي_ناميد_جراف": "pyoxigraph.Store.contains_named_graph",
    "بيوكسيجراف_فاريابل": "pyoxigraph.Variable",
    "بيوكسيجراف_كانونيكاليزاتيون_الجوريثم": "pyoxigraph.CanonicalizationAlgorithm",
    "بيوكسيجراف_كواد": "pyoxigraph.Quad",
    "بيوكسيجراف_كواد_بارسير": "pyoxigraph.QuadParser",
    "بيوكسيجراف_كويري_بولين": "pyoxigraph.QueryBoolean",
    "بيوكسيجراف_كويري_بولين_سيرياليز": "pyoxigraph.QueryBoolean.serialize",
    "بيوكسيجراف_كويري_تريبليس": "pyoxigraph.QueryTriples",
    "بيوكسيجراف_كويري_تريبليس_سيرياليز": "pyoxigraph.QueryTriples.serialize",
    "بيوكسيجراف_كويري_ريسولتس_فورمات": "pyoxigraph.QueryResultsFormat",
    "بيوكسيجراف_كويري_ريسولتس_فورمات_فروم_ميديا_نوع": "pyoxigraph.QueryResultsFormat.from_media_type",
    "بيوكسيجراف_كويري_ريسولتس_فورمات_فروم_يكستينسيون": "pyoxigraph.QueryResultsFormat.from_extension",
    "بيوكسيجراف_كويري_سولوتيون": "pyoxigraph.QuerySolution",
    "بيوكسيجراف_كويري_سولوتيونس": "pyoxigraph.QuerySolutions",
    "بيوكسيجراف_كويري_سولوتيونس_سيرياليز": "pyoxigraph.QuerySolutions.serialize",
    "بيوكسيجراف_ليتيرال": "pyoxigraph.Literal",
    "بيوكسيجراف_ناميد_نود": "pyoxigraph.NamedNode",
}

PYOXIGRAPH_CONSTS = {
}

IMPORT_MODULES = ['pyoxigraph', 'pyoxigraph.pyoxigraph']
IMPORT_CHECK = r"(?<![\w.])(?:pyoxigraph)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYOXIGRAPH_HELP = [
    "# pyoxigraph - مكتبة pyoxigraph للغة APL",
]

_PYOXIGRAPH_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyoxigraph_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYOXIGRAPH_CONSTS:
        return PYOXIGRAPH_CONSTS[word]
    if word in PYOXIGRAPH_FUNCS:
        return PYOXIGRAPH_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYOXIGRAPH_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYOXIGRAPH_TOKEN.sub(_pyoxigraph_replace, text)
