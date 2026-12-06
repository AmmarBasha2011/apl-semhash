"""مولّد تلقائياً — مكتبة semhash لـ APL.

مكتبة semhash للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية semhash، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SEMHASH_FUNCS = {
    "سيمهاش_داتاموديلس_دوبليكات_ريكورد": "semhash.datamodels.DuplicateRecord",
    "سيمهاش_داتاموديلس_ديدوبليكاتيون_نتيجة": "semhash.datamodels.DeduplicationResult",
    "سيمهاش_داتاموديلس_ديدوبليكاتيون_نتيجة_جلب_ليست_سيميلار_فروم_دوبليكاتيس": "semhash.datamodels.DeduplicationResult.get_least_similar_from_duplicates",
    "سيمهاش_داتاموديلس_ديدوبليكاتيون_نتيجة_ريثريشولد": "semhash.datamodels.DeduplicationResult.rethreshold",
    "سيمهاش_داتاموديلس_ديدوبليكاتيون_نتيجة_سيليكتيد_ويث_دوبليكاتيس": "semhash.datamodels.DeduplicationResult.selected_with_duplicates",
    "سيمهاش_داتاموديلس_سيليكتيد_ويث_دوبليكاتيس": "semhash.datamodels.SelectedWithDuplicates",
    "سيمهاش_داتاموديلس_صفّي_نتيجة": "semhash.datamodels.FilterResult",
    "سيمهاش_ريكوردس_احذف_يكساكت_دوبليكاتيس": "semhash.records.remove_exact_duplicates",
    "سيمهاش_ريكوردس_بريبار_ريكوردس": "semhash.records.prepare_records",
    "سيمهاش_ريكوردس_جمّع_ريكوردس_حسب_مفتاح": "semhash.records.group_records_by_key",
    "سيمهاش_ريكوردس_طبّق_ديدوبليكاتيون_نتيجة_إلى_سترينجس": "semhash.records.map_deduplication_result_to_strings",
    "سيمهاش_ريكوردس_فاليدات_كولومنس": "semhash.records.validate_columns",
    "سيمهاش_ريكوردس_قاموس_إلى_نص": "semhash.records.dict_to_string",
    "سيمهاش_سيمهاش_سيم_هاش": "semhash.semhash.SemHash",
    "سيمهاش_سيمهاش_سيم_هاش_جد_ريبريسينتاتيف": "semhash.semhash.SemHash.find_representative",
    "سيمهاش_سيمهاش_سيم_هاش_ديدوبليكات": "semhash.semhash.SemHash.deduplicate",
    "سيمهاش_سيمهاش_سيم_هاش_سيلف_جد_ريبريسينتاتيف": "semhash.semhash.SemHash.self_find_representative",
    "سيمهاش_سيمهاش_سيم_هاش_سيلف_ديدوبليكات": "semhash.semhash.SemHash.self_deduplicate",
    "سيمهاش_سيمهاش_سيم_هاش_سيلف_صفّي_اوتليرس": "semhash.semhash.SemHash.self_filter_outliers",
    "سيمهاش_سيمهاش_سيم_هاش_صفّي_اوتليرس": "semhash.semhash.SemHash.filter_outliers",
    "سيمهاش_سيمهاش_سيم_هاش_فروم_ريكوردس": "semhash.semhash.SemHash.from_records",
    "سيمهاش_سيمهاش_سيم_هاش_فروم_يمبيدينجس": "semhash.semhash.SemHash.from_embeddings",
    "سيمهاش_فهرس_فهرس": "semhash.index.Index",
    "سيمهاش_فهرس_فهرس_فروم_فيكتورس_اند_عناصر": "semhash.index.Index.from_vectors_and_items",
    "سيمهاش_فهرس_فهرس_كويري_توب_ك": "semhash.index.Index.query_top_k",
    "سيمهاش_فهرس_فهرس_كويري_ثريشولد": "semhash.index.Index.query_threshold",
    "سيمهاش_وتيلس_إلى_فروزينديكت": "semhash.utils.to_frozendict",
    "سيمهاش_وتيلس_سيليكت_كانونيكالس": "semhash.utils.select_canonicals",
    "سيمهاش_وتيلس_فيتوريز": "semhash.utils.featurize",
    "سيمهاش_وتيلس_كومبوت_كانديدات_حد": "semhash.utils.compute_candidate_limit",
    "سيمهاش_وتيلس_كويرك_قيمة": "semhash.utils.coerce_value",
    "سيمهاش_وتيلس_ماك_هاشابل": "semhash.utils.make_hashable",
    "سيمهاش_وتيلس_نورماليز": "semhash.utils.normalize",
    "سيمهاش_وتيلس_ينكودير": "semhash.utils.Encoder",
    "سيمهاش_وتيلس_ينكودير_ينكود": "semhash.utils.Encoder.encode",
}

SEMHASH_CONSTS = {
    "سيمهاش_فهرس_MAX_نيغبورس": "semhash.index.MAX_NEIGHBORS",
    "سيمهاش_فهرس_نيغبورس_PER_QUERY": "semhash.index.NEIGHBORS_PER_QUERY",
    "سيمهاش_وتيلس_MAX_نيغبورس": "semhash.utils.MAX_NEIGHBORS",
    "سيمهاش_وتيلس_نيغبورس_PER_QUERY": "semhash.utils.NEIGHBORS_PER_QUERY",
}

IMPORT_MODULES = ['semhash', 'semhash.datamodels', 'semhash.index', 'semhash.records', 'semhash.semhash', 'semhash.utils']
IMPORT_CHECK = r"(?<![\w.])(?:semhash)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SEMHASH_HELP = [
    "# semhash - مكتبة semhash للغة APL",
]

_SEMHASH_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _semhash_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SEMHASH_CONSTS:
        return SEMHASH_CONSTS[word]
    if word in SEMHASH_FUNCS:
        return SEMHASH_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SEMHASH_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SEMHASH_TOKEN.sub(_semhash_replace, text)
