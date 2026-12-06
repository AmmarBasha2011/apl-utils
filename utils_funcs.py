"""مولّد تلقائياً — مكتبة utils لـ APL.

مكتبة utils للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية utils، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

UTILS_FUNCS = {
    "وتيلس_بولس_كسور": "utils.bools.xor",
    "وتيلس_داتيس_أيام_اجو": "utils.dates.days_ago",
    "وتيلس_داتيس_أيام_اهيد": "utils.dates.days_ahead",
    "وتيلس_داتيس_إلى_تاريخ_ووقت": "utils.dates.to_datetime",
    "وتيلس_داتيس_تاريخ_فروم_نص": "utils.dates.date_from_string",
    "وتيلس_داتيس_ديسكونتينواوس_وقت_بيريود": "utils.dates.DiscontinuousTimePeriod",
    "وتيلس_داتيس_وقت_بيريود": "utils.dates.TimePeriod",
    "وتيلس_داتيس_وقت_بيريود_جلب_كونتينينج_بيريود": "utils.dates.TimePeriod.get_containing_period",
    "وتيلس_داتيس_وقت_بيريود_وفيرلابس": "utils.dates.TimePeriod.overlaps",
    "وتيلس_داتيس_وقت_بيريود_يحتوي": "utils.dates.TimePeriod.contains",
    "وتيلس_ديكتس_تشينيد_قاموس_تشينيد_قاموس": "utils.dicts.chained_dict.ChainedDict",
    "وتيلس_ديكتس_تشينيد_قاموس_تشينيد_قاموس_عناصر": "utils.dicts.chained_dict.ChainedDict.items",
    "وتيلس_ديكتس_تشينيد_قاموس_تشينيد_قاموس_مفاتيح": "utils.dicts.chained_dict.ChainedDict.keys",
    "وتيلس_ديكتس_تشينيد_قاموس_تشينيد_قاموس_يتيركيس": "utils.dicts.chained_dict.ChainedDict.iterkeys",
    "وتيلس_ديكتس_تشينيد_قاموس_تشينيد_قاموس_يتيريتيمس": "utils.dicts.chained_dict.ChainedDict.iteritems",
    "وتيلس_ديكتس_ليميتيد_قاموس_ليميتيد_قاموس": "utils.dicts.limited_dict.LimitedDict",
    "وتيلس_ديكتس_هيلبيرس_تقاطع": "utils.dicts.helpers.intersection",
    "وتيلس_ديكتس_هيلبيرس_سوبتراكت": "utils.dicts.helpers.subtract",
    "وتيلس_ديكتس_هيلبيرس_سوبتراكت_حسب_مفتاح": "utils.dicts.helpers.subtract_by_key",
    "وتيلس_ديكتس_هيلبيرس_سيتديفاولتس": "utils.dicts.helpers.setdefaults",
    "وتيلس_ديكتس_هيلبيرس_فروم_كيد_يتيرابل": "utils.dicts.helpers.from_keyed_iterable",
    "وتيلس_ديكتس_هيلبيرس_وينو_حسب_مفاتيح": "utils.dicts.helpers.winnow_by_keys",
    "وتيلس_ديكتس_هيلبيرس_وينويد_نتيجة": "utils.dicts.helpers.WinnowedResult",
    "وتيلس_ليستس_سطّح": "utils.lists.flatten",
    "وتيلس_ليستس_فلات_طبّق": "utils.lists.flat_map",
    "وتيلس_ليستس_ونليست": "utils.lists.unlist",
    "وتيلس_ماث_ضرب": "utils.math.product",
    "وتيلس_وبجيكتس_جلب_اتر": "utils.objects.get_attr",
    "وتيلس_وبجيكتس_يموتابل": "utils.objects.immutable",
    "وتيلس_وبجيكتس_يموتابل_غلاف": "utils.objects.ImmutableWrapper",
    "وتيلس_ينوم_ينوم": "utils.enum.Enum",
    "وتيلس_ينوم_ينوم_عنصر": "utils.enum.EnumItem",
}

UTILS_CONSTS = {
}

IMPORT_MODULES = ['utils', 'utils.bools', 'utils.dates', 'utils.dicts.chained_dict', 'utils.dicts.helpers', 'utils.dicts.limited_dict', 'utils.enum', 'utils.lists', 'utils.math', 'utils.objects']
IMPORT_CHECK = r"(?<![\w.])(?:utils)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

UTILS_HELP = [
    "# utils - مكتبة utils للغة APL",
]

_UTILS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _utils_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in UTILS_CONSTS:
        return UTILS_CONSTS[word]
    if word in UTILS_FUNCS:
        return UTILS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def UTILS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _UTILS_TOKEN.sub(_utils_replace, text)
