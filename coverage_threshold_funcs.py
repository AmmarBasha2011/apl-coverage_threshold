"""مولّد تلقائياً — مكتبة coverage_threshold لـ APL.

مكتبة coverage_threshold للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية coverage_threshold، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

COVERAGE_THRESHOLD_FUNCS = {
    "كوفيراج_ثريشولد_كلي_ارجس_ارجس_ناميسباك": "coverage_threshold.cli.args.ArgsNamespace",
    "كوفيراج_ثريشولد_كلي_ارجس_كومبين_إعداد_ويث_ارجس": "coverage_threshold.cli.args.combine_config_with_args",
    "كوفيراج_ثريشولد_كلي_اقرأ_إعداد_اقرأ_إعداد": "coverage_threshold.cli.read_config.read_config",
    "كوفيراج_ثريشولد_كلي_اقرأ_ريبورت_اقرأ_ريبورت": "coverage_threshold.cli.read_report.read_report",
    "كوفيراج_ثريشولد_ليب_التيرناتيف_فالباك": "coverage_threshold.lib.alternative.fallback",
    "كوفيراج_ثريشولد_ليب_تشيك_نتيجة_باس": "coverage_threshold.lib.check_result.Pass",
    "كوفيراج_ثريشولد_ليب_تشيك_نتيجة_فولد_تشيك_ريسولتس": "coverage_threshold.lib.check_result.fold_check_results",
    "كوفيراج_ثريشولد_ليب_تشيك_نتيجة_فيل": "coverage_threshold.lib.check_result.Fail",
    "كوفيراج_ثريشولد_ليب_تشيك_نتيجة_كومبين_تشيك_ريسولتس": "coverage_threshold.lib.check_result.combine_check_results",
    "كوفيراج_ثريشولد_موديل_إعداد_إعداد": "coverage_threshold.model.config.Config",
    "كوفيراج_ثريشولد_موديل_إعداد_إعداد_بارس": "coverage_threshold.model.config.Config.parse",
    "كوفيراج_ثريشولد_موديل_إعداد_مودول_إعداد": "coverage_threshold.model.config.ModuleConfig",
    "كوفيراج_ثريشولد_موديل_إعداد_مودول_إعداد_بارس": "coverage_threshold.model.config.ModuleConfig.parse",
    "كوفيراج_ثريشولد_موديل_ريبورت_ريبورت_موديل": "coverage_threshold.model.report.ReportModel",
    "كوفيراج_ثريشولد_موديل_ريبورت_ريبورت_موديل_بارس": "coverage_threshold.model.report.ReportModel.parse",
    "كوفيراج_ثريشولد_موديل_ريبورت_ريبورت_ميتاداتا": "coverage_threshold.model.report.ReportMetadata",
    "كوفيراج_ثريشولد_موديل_ريبورت_ريبورت_ميتاداتا_بارس": "coverage_threshold.model.report.ReportMetadata.parse",
    "كوفيراج_ثريشولد_موديل_ريبورت_كوفيراج_سوماري_موديل": "coverage_threshold.model.report.CoverageSummaryModel",
    "كوفيراج_ثريشولد_موديل_ريبورت_كوفيراج_سوماري_موديل_بارس": "coverage_threshold.model.report.CoverageSummaryModel.parse",
    "كوفيراج_ثريشولد_موديل_ريبورت_ملف_كوفيراج_موديل": "coverage_threshold.model.report.FileCoverageModel",
    "كوفيراج_ثريشولد_موديل_ريبورت_ملف_كوفيراج_موديل_بارس": "coverage_threshold.model.report.FileCoverageModel.parse",
    "كوفيراج_ثريشولد_موديل_وتيل_بارس_خيار_فيلد": "coverage_threshold.model.util.parse_option_field",
    "كوفيراج_ثريشولد_موديل_وتيل_نورماليز_مسار": "coverage_threshold.model.util.normalize_path",
}

COVERAGE_THRESHOLD_CONSTS = {
    "كوفيراج_ثريشولد_كلي_كولورس_BOLD": "coverage_threshold.cli.colors.BOLD",
    "كوفيراج_ثريشولد_كلي_كولورس_ENDC": "coverage_threshold.cli.colors.ENDC",
    "كوفيراج_ثريشولد_كلي_كولورس_FAIL": "coverage_threshold.cli.colors.FAIL",
    "كوفيراج_ثريشولد_كلي_كولورس_هيدير": "coverage_threshold.cli.colors.HEADER",
    "كوفيراج_ثريشولد_كلي_كولورس_وارنينج": "coverage_threshold.cli.colors.WARNING",
    "كوفيراج_ثريشولد_كلي_كولورس_وكبلوي": "coverage_threshold.cli.colors.OKBLUE",
    "كوفيراج_ثريشولد_كلي_كولورس_وكجرين": "coverage_threshold.cli.colors.OKGREEN",
    "كوفيراج_ثريشولد_كلي_كولورس_وكسيان": "coverage_threshold.cli.colors.OKCYAN",
    "كوفيراج_ثريشولد_كلي_كولورس_ونديرلين": "coverage_threshold.cli.colors.UNDERLINE",
    "كوفيراج_ثريشولد_ليب_تشيك_نتيجة_TYPE_تشيكينج": "coverage_threshold.lib.check_result.TYPE_CHECKING",
}

IMPORT_MODULES = ['coverage_threshold', 'coverage_threshold.cli.args', 'coverage_threshold.cli.colors', 'coverage_threshold.cli.main', 'coverage_threshold.cli.read_config', 'coverage_threshold.cli.read_report', 'coverage_threshold.lib.alternative', 'coverage_threshold.lib.check_result', 'coverage_threshold.model.config', 'coverage_threshold.model.report', 'coverage_threshold.model.util']
IMPORT_CHECK = r"(?<![\w.])(?:coverage_threshold)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

COVERAGE_THRESHOLD_HELP = [
    "# coverage_threshold - مكتبة coverage_threshold للغة APL",
]

_COVERAGE_THRESHOLD_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _coverage_threshold_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in COVERAGE_THRESHOLD_CONSTS:
        return COVERAGE_THRESHOLD_CONSTS[word]
    if word in COVERAGE_THRESHOLD_FUNCS:
        return COVERAGE_THRESHOLD_FUNCS[word] + (open_paren or "")
    return match.group(0)


def COVERAGE_THRESHOLD_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _COVERAGE_THRESHOLD_TOKEN.sub(_coverage_threshold_replace, text)
