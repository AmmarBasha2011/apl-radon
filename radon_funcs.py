"""مولّد تلقائياً — مكتبة radon لـ APL.

مقاييس تعقيد الشيفرة.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية radon، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

RADON_FUNCS = {
    "رادون_راو_اناليز": "radon.raw.analyze",
    "رادون_راو_مودول": "radon.raw.Module",
    "رادون_راو_يس_سينجل_توكين": "radon.raw.is_single_token",
    "رادون_فيسيتورس_فونكتيون": "radon.visitors.Function",
    "رادون_فيسيتورس_كلاس": "radon.visitors.Class",
    "رادون_فيسيتورس_كود_2_است": "radon.visitors.code2ast",
    "رادون_فيسيتورس_كود_فيسيتور": "radon.visitors.CodeVisitor",
    "رادون_فيسيتورس_كود_فيسيتور_جلب_اسم": "radon.visitors.CodeVisitor.get_name",
    "رادون_فيسيتورس_كود_فيسيتور_فروم_است": "radon.visitors.CodeVisitor.from_ast",
    "رادون_فيسيتورس_كود_فيسيتور_فروم_كود": "radon.visitors.CodeVisitor.from_code",
    "رادون_فيسيتورس_كومبليكسيتي_فيسيتور": "radon.visitors.ComplexityVisitor",
    "رادون_فيسيتورس_كومبليكسيتي_فيسيتور_جينيريك_فيسيت": "radon.visitors.ComplexityVisitor.generic_visit",
    "رادون_فيسيتورس_كومبليكسيتي_فيسيتور_فيسيت_اسيرت": "radon.visitors.ComplexityVisitor.visit_Assert",
    "رادون_فيسيتورس_كومبليكسيتي_فيسيتور_فيسيت_اسينك_فونكتيون_ديف": "radon.visitors.ComplexityVisitor.visit_AsyncFunctionDef",
    "رادون_فيسيتورس_كومبليكسيتي_فيسيتور_فيسيت_فونكتيون_ديف": "radon.visitors.ComplexityVisitor.visit_FunctionDef",
    "رادون_فيسيتورس_كومبليكسيتي_فيسيتور_فيسيت_كلاس_ديف": "radon.visitors.ComplexityVisitor.visit_ClassDef",
    "رادون_فيسيتورس_هالستيد_فيسيتور": "radon.visitors.HalsteadVisitor",
    "رادون_فيسيتورس_هالستيد_فيسيتور_ديسباتش": "radon.visitors.HalsteadVisitor.dispatch",
    "رادون_فيسيتورس_هالستيد_فيسيتور_فيسيت_اسينك_فونكتيون_ديف": "radon.visitors.HalsteadVisitor.visit_AsyncFunctionDef",
    "رادون_فيسيتورس_هالستيد_فيسيتور_فيسيت_اوج_اسيجن": "radon.visitors.HalsteadVisitor.visit_AugAssign",
    "رادون_فيسيتورس_هالستيد_فيسيتور_فيسيت_فونكتيون_ديف": "radon.visitors.HalsteadVisitor.visit_FunctionDef",
    "رادون_كلي_إعداد": "radon.cli.Config",
    "رادون_كلي_إعداد_فروم_فونكتيون": "radon.cli.Config.from_function",
    "رادون_كلي_اوتستريم": "radon.cli.outstream",
    "رادون_كلي_تولس_تكرار_فيليناميس": "radon.cli.tools.iter_filenames",
    "رادون_كلي_تولس_جلب_ريميدياتيون_بوينتس": "radon.cli.tools.get_remediation_points",
    "رادون_كلي_تولس_جلب_فينجيربرينت": "radon.cli.tools.get_fingerprint",
    "رادون_كلي_تولس_جلب_كونتينت": "radon.cli.tools.get_content",
    "رادون_كلي_تولس_راو_إلى_قاموس": "radon.cli.tools.raw_to_dict",
    "رادون_كلي_تولس_ستريب_يبيثون": "radon.cli.tools.strip_ipython",
    "رادون_كلي_تولس_صفّي_اوت": "radon.cli.tools.filter_out",
    "رادون_كلي_تولس_فورمات_ك_يسوي": "radon.cli.tools.format_cc_issue",
    "رادون_كلي_تولس_قاموس_إلى_كسمل": "radon.cli.tools.dict_to_xml",
    "رادون_كلي_تولس_قاموس_إلى_كوديكليمات_يسويس": "radon.cli.tools.dict_to_codeclimate_issues",
    "رادون_كلي_تولس_قاموس_إلى_مد": "radon.cli.tools.dict_to_md",
    "رادون_كلي_تولس_ك_إلى_تيرمينال": "radon.cli.tools.cc_to_terminal",
    "رادون_كلي_تولس_ك_إلى_قاموس": "radon.cli.tools.cc_to_dict",
    "رادون_كلي_تولس_يكسبلور_ديريكتوريس": "radon.cli.tools.explore_directories",
    "رادون_كلي_راو": "radon.cli.raw",
    "رادون_كلي_سجل": "radon.cli.log",
    "رادون_كلي_سجل_خطأ": "radon.cli.log_error",
    "رادون_كلي_سجل_قائمة": "radon.cli.log_list",
    "رادون_كلي_سجل_نتيجة": "radon.cli.log_result",
    "رادون_كلي_ك": "radon.cli.cc",
    "رادون_كلي_كولورس_كولور_ينابليد": "radon.cli.colors.color_enabled",
    "رادون_كلي_ملف_إعداد": "radon.cli.FileConfig",
    "رادون_كلي_ملف_إعداد_تومل_إعداد": "radon.cli.FileConfig.toml_config",
    "رادون_كلي_ملف_إعداد_جلب_قيمة": "radon.cli.FileConfig.get_value",
    "رادون_كلي_ملف_إعداد_ملف_إعداد": "radon.cli.FileConfig.file_config",
    "رادون_كلي_مي": "radon.cli.mi",
    "رادون_كلي_هارفيست_CC_هارفيستير": "radon.cli.harvest.CCHarvester",
    "رادون_كلي_هارفيست_CC_هارفيستير_إلى_تيرمينال": "radon.cli.harvest.CCHarvester.to_terminal",
    "رادون_كلي_هارفيست_CC_هارفيستير_اس_جسون": "radon.cli.harvest.CCHarvester.as_json",
    "رادون_كلي_هارفيست_CC_هارفيستير_اس_كسمل": "radon.cli.harvest.CCHarvester.as_xml",
    "رادون_كلي_هارفيست_CC_هارفيستير_اس_كوديكليمات_يسويس": "radon.cli.harvest.CCHarvester.as_codeclimate_issues",
    "رادون_كلي_هارفيست_CC_هارفيستير_اس_مد": "radon.cli.harvest.CCHarvester.as_md",
    "رادون_كلي_هارفيست_CC_هارفيستير_جوبل": "radon.cli.harvest.CCHarvester.gobble",
    "رادون_كلي_هارفيست_HC_هارفيستير": "radon.cli.harvest.HCHarvester",
    "رادون_كلي_هارفيست_HC_هارفيستير_إلى_تيرمينال": "radon.cli.harvest.HCHarvester.to_terminal",
    "رادون_كلي_هارفيست_HC_هارفيستير_اس_جسون": "radon.cli.harvest.HCHarvester.as_json",
    "رادون_كلي_هارفيست_HC_هارفيستير_جوبل": "radon.cli.harvest.HCHarvester.gobble",
    "رادون_كلي_هارفيست_MI_هارفيستير": "radon.cli.harvest.MIHarvester",
    "رادون_كلي_هارفيست_MI_هارفيستير_إلى_تيرمينال": "radon.cli.harvest.MIHarvester.to_terminal",
    "رادون_كلي_هارفيست_MI_هارفيستير_اس_جسون": "radon.cli.harvest.MIHarvester.as_json",
    "رادون_كلي_هارفيست_MI_هارفيستير_اس_كسمل": "radon.cli.harvest.MIHarvester.as_xml",
    "رادون_كلي_هارفيست_MI_هارفيستير_جوبل": "radon.cli.harvest.MIHarvester.gobble",
    "رادون_كلي_هارفيست_راو_هارفيستير": "radon.cli.harvest.RawHarvester",
    "رادون_كلي_هارفيست_راو_هارفيستير_إلى_تيرمينال": "radon.cli.harvest.RawHarvester.to_terminal",
    "رادون_كلي_هارفيست_راو_هارفيستير_اس_كسمل": "radon.cli.harvest.RawHarvester.as_xml",
    "رادون_كلي_هارفيست_راو_هارفيستير_جوبل": "radon.cli.harvest.RawHarvester.gobble",
    "رادون_كلي_هارفيست_هارفيستير": "radon.cli.harvest.Harvester",
    "رادون_كلي_هارفيست_هارفيستير_إلى_تيرمينال": "radon.cli.harvest.Harvester.to_terminal",
    "رادون_كلي_هارفيست_هارفيستير_اس_جسون": "radon.cli.harvest.Harvester.as_json",
    "رادون_كلي_هارفيست_هارفيستير_اس_كسمل": "radon.cli.harvest.Harvester.as_xml",
    "رادون_كلي_هارفيست_هارفيستير_اس_كوديكليمات_يسويس": "radon.cli.harvest.Harvester.as_codeclimate_issues",
    "رادون_كلي_هارفيست_هارفيستير_اس_مد": "radon.cli.harvest.Harvester.as_md",
    "رادون_كلي_هارفيست_هارفيستير_جوبل": "radon.cli.harvest.Harvester.gobble",
    "رادون_كلي_هارفيست_هارفيستير_شغّل": "radon.cli.harvest.Harvester.run",
    "رادون_كلي_هارفيست_هال_ريبورت_إلى_تيرمينال": "radon.cli.harvest.hal_report_to_terminal",
    "رادون_كلي_هال": "radon.cli.hal",
    "رادون_كومبليكسيتي_أضف_ينير_بلوكس": "radon.complexity.add_inner_blocks",
    "رادون_كومبليكسيتي_ك_رانك": "radon.complexity.cc_rank",
    "رادون_كومبليكسيتي_ك_فيسيت": "radon.complexity.cc_visit",
    "رادون_كومبليكسيتي_ك_فيسيت_است": "radon.complexity.cc_visit_ast",
    "رادون_كومبليكسيتي_متوسط_كومبليكسيتي": "radon.complexity.average_complexity",
    "رادون_كومبليكسيتي_مرتب_ريسولتس": "radon.complexity.sorted_results",
    "رادون_كونتريب_فلاك_8_فلاك_8_تشيكير": "radon.contrib.flake8.Flake8Checker",
    "رادون_كونتريب_فلاك_8_فلاك_8_تشيكير_أضف_خيارات": "radon.contrib.flake8.Flake8Checker.add_options",
    "رادون_كونتريب_فلاك_8_فلاك_8_تشيكير_بارس_خيارات": "radon.contrib.flake8.Flake8Checker.parse_options",
    "رادون_كونتريب_فلاك_8_فلاك_8_تشيكير_شغّل": "radon.contrib.flake8.Flake8Checker.run",
    "رادون_ميتريكس_مي_باراميتيرس": "radon.metrics.mi_parameters",
    "رادون_ميتريكس_مي_رانك": "radon.metrics.mi_rank",
    "رادون_ميتريكس_مي_فيسيت": "radon.metrics.mi_visit",
    "رادون_ميتريكس_مي_كومبوت": "radon.metrics.mi_compute",
    "رادون_ميتريكس_ه_فيسيت": "radon.metrics.h_visit",
    "رادون_ميتريكس_ه_فيسيت_است": "radon.metrics.h_visit_ast",
    "رادون_ميتريكس_هالستيد": "radon.metrics.Halstead",
    "رادون_ميتريكس_هالستيد_ريبورت": "radon.metrics.HalsteadReport",
    "رادون_ميتريكس_هالستيد_فيسيتور_ريبورت": "radon.metrics.halstead_visitor_report",
    "رادون_مين": "radon.main",
}

RADON_CONSTS = {
    "رادون_راو_EM": "radon.raw.EM",
    "رادون_راو_NL": "radon.raw.NL",
    "رادون_راو_OP": "radon.raw.OP",
    "رادون_راو_كومينت": "radon.raw.COMMENT",
    "رادون_راو_نيولين": "radon.raw.NEWLINE",
    "رادون_كلي_RED": "radon.cli.RED",
    "رادون_كلي_RESET": "radon.cli.RESET",
    "رادون_كلي_إعداد_سيكتيون_NAME": "radon.cli.CONFIG_SECTION_NAME",
    "رادون_كلي_بريغت": "radon.cli.BRIGHT",
    "رادون_كلي_تولس_RESET": "radon.cli.tools.RESET",
    "رادون_كلي_تولس_بريغت": "radon.cli.tools.BRIGHT",
    "رادون_كلي_تولس_تيمبلات": "radon.cli.tools.TEMPLATE",
    "رادون_كلي_تولس_سوبورتس_IPYNB": "radon.cli.tools.SUPPORTS_IPYNB",
    "رادون_كلي_تومليب_بريسينت": "radon.cli.TOMLLIB_PRESENT",
    "رادون_كلي_كولورس_CYAN": "radon.cli.colors.CYAN",
    "رادون_كلي_كولورس_GREEN": "radon.cli.colors.GREEN",
    "رادون_كلي_كولورس_RED": "radon.cli.colors.RED",
    "رادون_كلي_كولورس_RESET": "radon.cli.colors.RESET",
    "رادون_كلي_كولورس_WHITE": "radon.cli.colors.WHITE",
    "رادون_كلي_كولورس_بريغت": "radon.cli.colors.BRIGHT",
    "رادون_كلي_كولورس_تيمبلات": "radon.cli.colors.TEMPLATE",
    "رادون_كلي_كولورس_ماجينتا": "radon.cli.colors.MAGENTA",
    "رادون_كلي_كولورس_يلو": "radon.cli.colors.YELLOW",
    "رادون_كلي_هارفيست_RESET": "radon.cli.harvest.RESET",
    "رادون_كلي_هارفيست_سوبورتس_IPYNB": "radon.cli.harvest.SUPPORTS_IPYNB",
}

IMPORT_MODULES = ['radon', 'radon.cli', 'radon.cli.colors', 'radon.cli.harvest', 'radon.cli.tools', 'radon.complexity', 'radon.contrib.flake8', 'radon.metrics', 'radon.raw', 'radon.visitors']
IMPORT_CHECK = r"(?<![\w.])(?:radon)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

RADON_HELP = [
    "# radon - مقاييس تعقيد الشيفرة",
]

_RADON_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _radon_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in RADON_CONSTS:
        return RADON_CONSTS[word]
    if word in RADON_FUNCS:
        return RADON_FUNCS[word] + (open_paren or "")
    return match.group(0)


def RADON_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _RADON_TOKEN.sub(_radon_replace, text)
