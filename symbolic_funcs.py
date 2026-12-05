"""مولّد تلقائياً — مكتبة symbolic لـ APL.

مكتبة symbolic للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية symbolic، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SYMBOLIC_FUNCS = {
    "سيمبوليك_ارتش_جلب_يب_ريج_اسم": "symbolic.arch_get_ip_reg_name",
    "سيمبوليك_ارتش_هل_كنون": "symbolic.arch_is_known",
    "سيمبوليك_ارتشيف": "symbolic.Archive",
    "سيمبوليك_ارتشيف_افتح": "symbolic.Archive.open",
    "سيمبوليك_ارتشيف_تكرار_وبجيكتس": "symbolic.Archive.iter_objects",
    "سيمبوليك_ارتشيف_جلب_وبجيكت": "symbolic.Archive.get_object",
    "سيمبوليك_ارتشيف_فروم_بايتات": "symbolic.Archive.from_bytes",
    "سيمبوليك_بارس_ادر": "symbolic.parse_addr",
    "سيمبوليك_بارس_ديبوج_يد_خطأ": "symbolic.ParseDebugIdError",
    "سيمبوليك_بارس_ساورك_طبّق_خطأ": "symbolic.ParseSourceMapError",
    "سيمبوليك_بانيك": "symbolic.Panic",
    "سيمبوليك_بروجوارد_مابير": "symbolic.ProguardMapper",
    "سيمبوليك_بروجوارد_مابير_افتح": "symbolic.ProguardMapper.open",
    "سيمبوليك_بروجوارد_مابير_ريماب_فرام": "symbolic.ProguardMapper.remap_frame",
    "سيمبوليك_بروجوارد_مابير_ريماب_كلاس": "symbolic.ProguardMapper.remap_class",
    "سيمبوليك_بروجوارد_مابير_ريماب_ميثود": "symbolic.ProguardMapper.remap_method",
    "سيمبوليك_بك_سيمبول_طبّق": "symbolic.BcSymbolMap",
    "سيمبوليك_بك_سيمبول_طبّق_افتح": "symbolic.BcSymbolMap.open",
    "سيمبوليك_جافا_ستاك_فرام": "symbolic.JavaStackFrame",
    "سيمبوليك_جد_بيست_ينستروكتيون": "symbolic.find_best_instruction",
    "سيمبوليك_دوارف_خطأ": "symbolic.DwarfError",
    "سيمبوليك_دوارف_خطأ_كوروبتيد_بيانات": "symbolic.DwarfErrorCorruptedData",
    "سيمبوليك_دوارف_خطأ_ونكنون": "symbolic.DwarfErrorUnknown",
    "سيمبوليك_دوارف_خطأ_ونيكسبيكتيد_ينلين": "symbolic.DwarfErrorUnexpectedInline",
    "سيمبوليك_دوارف_خطأ_ينفاليد_ملف_ريف": "symbolic.DwarfErrorInvalidFileRef",
    "سيمبوليك_دوارف_خطأ_ينفاليد_ونيت_ريف": "symbolic.DwarfErrorInvalidUnitRef",
    "سيمبوليك_دوارف_خطأ_ينفيرتيد_فونكتيون_مدى": "symbolic.DwarfErrorInvertedFunctionRange",
    "سيمبوليك_ديبوجينفو_وبجيكت_ريف": "symbolic.debuginfo.ObjectRef",
    "سيمبوليك_ساورك_طبّق_توكين_طابق": "symbolic.SourceMapTokenMatch",
    "سيمبوليك_ساورك_طبّق_ذاكرة_مؤقتة": "symbolic.SourceMapCache",
    "سيمبوليك_ساورك_طبّق_ذاكرة_مؤقتة_توكين": "symbolic.SourceMapCacheToken",
    "سيمبوليك_ساورك_طبّق_ذاكرة_مؤقتة_فروم_بايتات": "symbolic.SourceMapCache.from_bytes",
    "سيمبوليك_ساورك_طبّق_ذاكرة_مؤقتة_لوكوب": "symbolic.SourceMapCache.lookup",
    "سيمبوليك_ساورك_طبّق_عرض": "symbolic.SourceMapView",
    "سيمبوليك_ساورك_طبّق_عرض_تكرار_ساورسيس": "symbolic.SourceMapView.iter_sources",
    "سيمبوليك_ساورك_طبّق_عرض_جلب_ساورسيفيو": "symbolic.SourceMapView.get_sourceview",
    "سيمبوليك_ساورك_طبّق_عرض_جلب_ساورك_اسم": "symbolic.SourceMapView.get_source_name",
    "سيمبوليك_ساورك_طبّق_عرض_جلب_ساورك_كونتينتس": "symbolic.SourceMapView.get_source_contents",
    "سيمبوليك_ساورك_طبّق_عرض_فروم_جسون_بايتات": "symbolic.SourceMapView.from_json_bytes",
    "سيمبوليك_ساورك_طبّق_عرض_لوكوب": "symbolic.SourceMapView.lookup",
    "سيمبوليك_ساورك_عرض": "symbolic.SourceView",
    "سيمبوليك_ساورك_عرض_جلب_ساورك": "symbolic.SourceView.get_source",
    "سيمبوليك_ساورك_عرض_فروم_بايتات": "symbolic.SourceView.from_bytes",
    "سيمبوليك_ساورك_لوكاتيون": "symbolic.SourceLocation",
    "سيمبوليك_ستريب_كومون_مسار_بريفيكس": "symbolic.strip_common_path_prefix",
    "سيمبوليك_سيم_ذاكرة_مؤقتة": "symbolic.SymCache",
    "سيمبوليك_سيم_ذاكرة_مؤقتة_افتح": "symbolic.SymCache.open",
    "سيمبوليك_سيم_ذاكرة_مؤقتة_افتح_تدفق": "symbolic.SymCache.open_stream",
    "سيمبوليك_سيم_ذاكرة_مؤقتة_خطأ": "symbolic.SymCacheError",
    "سيمبوليك_سيم_ذاكرة_مؤقتة_خطأ_اكتب_فيليد": "symbolic.SymCacheErrorWriteFailed",
    "سيمبوليك_سيم_ذاكرة_مؤقتة_خطأ_باد_ديبوج_ملف": "symbolic.SymCacheErrorBadDebugFile",
    "سيمبوليك_سيم_ذاكرة_مؤقتة_خطأ_باد_ذاكرة_مؤقتة_ملف": "symbolic.SymCacheErrorBadCacheFile",
    "سيمبوليك_سيم_ذاكرة_مؤقتة_خطأ_باد_سيجمينت": "symbolic.SymCacheErrorBadSegment",
    "سيمبوليك_سيم_ذاكرة_مؤقتة_خطأ_باد_ملف_ماجيك": "symbolic.SymCacheErrorBadFileMagic",
    "سيمبوليك_سيم_ذاكرة_مؤقتة_خطأ_باد_ملف_هيدير": "symbolic.SymCacheErrorBadFileHeader",
    "سيمبوليك_سيم_ذاكرة_مؤقتة_خطأ_تو_كثير_قيم": "symbolic.SymCacheErrorTooManyValues",
    "سيمبوليك_سيم_ذاكرة_مؤقتة_خطأ_قيمة_تو_لارج": "symbolic.SymCacheErrorValueTooLarge",
    "سيمبوليك_سيم_ذاكرة_مؤقتة_خطأ_ميسينج_ديبوج_سيكتيون": "symbolic.SymCacheErrorMissingDebugSection",
    "سيمبوليك_سيم_ذاكرة_مؤقتة_خطأ_ميسينج_ديبوج_معلومات": "symbolic.SymCacheErrorMissingDebugInfo",
    "سيمبوليك_سيم_ذاكرة_مؤقتة_خطأ_ونسوبورتيد_ديبوج_كيند": "symbolic.SymCacheErrorUnsupportedDebugKind",
    "سيمبوليك_سيم_ذاكرة_مؤقتة_خطأ_ونسوبورتيد_فيرسيون": "symbolic.SymCacheErrorUnsupportedVersion",
    "سيمبوليك_سيم_ذاكرة_مؤقتة_خطأ_ونكنون": "symbolic.SymCacheErrorUnknown",
    "سيمبوليك_سيم_ذاكرة_مؤقتة_فروم_بايتات": "symbolic.SymCache.from_bytes",
    "سيمبوليك_سيم_ذاكرة_مؤقتة_فروم_وبجيكت": "symbolic.SymCache.from_object",
    "سيمبوليك_سيم_ذاكرة_مؤقتة_فرّغ_ينتو": "symbolic.SymCache.dump_into",
    "سيمبوليك_سيم_ذاكرة_مؤقتة_لوكوب": "symbolic.SymCache.lookup",
    "سيمبوليك_سيمبوليك_خطأ": "symbolic.SymbolicError",
    "سيمبوليك_كفي_خطأ": "symbolic.CfiError",
    "سيمبوليك_كفي_خطأ_اكتب_خطأ": "symbolic.CfiErrorWriteError",
    "سيمبوليك_كفي_خطأ_باد_ديبوج_معلومات": "symbolic.CfiErrorBadDebugInfo",
    "سيمبوليك_كفي_خطأ_باد_ملف_ماجيك": "symbolic.CfiErrorBadFileMagic",
    "سيمبوليك_كفي_خطأ_ميسينج_ديبوج_معلومات": "symbolic.CfiErrorMissingDebugInfo",
    "سيمبوليك_كفي_خطأ_ونسوبورتيد_ارتش": "symbolic.CfiErrorUnsupportedArch",
    "سيمبوليك_كفي_خطأ_ونسوبورتيد_ديبوج_فورمات": "symbolic.CfiErrorUnsupportedDebugFormat",
    "سيمبوليك_كفي_خطأ_ونكنون": "symbolic.CfiErrorUnknown",
    "سيمبوليك_كفي_خطأ_ينفاليد_ادريس": "symbolic.CfiErrorInvalidAddress",
    "سيمبوليك_كفي_ذاكرة_مؤقتة": "symbolic.CfiCache",
    "سيمبوليك_كفي_ذاكرة_مؤقتة_افتح": "symbolic.CfiCache.open",
    "سيمبوليك_كفي_ذاكرة_مؤقتة_افتح_تدفق": "symbolic.CfiCache.open_stream",
    "سيمبوليك_كفي_ذاكرة_مؤقتة_اكتب_إلى": "symbolic.CfiCache.write_to",
    "سيمبوليك_كفي_ذاكرة_مؤقتة_فروم_وبجيكت": "symbolic.CfiCache.from_object",
    "سيمبوليك_كومون_مسار_اربط": "symbolic.common_path_join",
    "سيمبوليك_نو_خطأ": "symbolic.NoError",
    "سيمبوليك_نورماليز_ارتش": "symbolic.normalize_arch",
    "سيمبوليك_نورماليز_ديبوج_يد": "symbolic.normalize_debug_id",
    "سيمبوليك_نورماليز_كود_يد": "symbolic.normalize_code_id",
    "سيمبوليك_وبجيكت": "symbolic.Object",
    "سيمبوليك_وبجيكت_خطأ": "symbolic.ObjectError",
    "سيمبوليك_وبجيكت_خطأ_باد_بدب_وبجيكت": "symbolic.ObjectErrorBadPdbObject",
    "سيمبوليك_وبجيكت_خطأ_باد_بريكباد_وبجيكت": "symbolic.ObjectErrorBadBreakpadObject",
    "سيمبوليك_وبجيكت_خطأ_باد_بي_وبجيكت": "symbolic.ObjectErrorBadPeObject",
    "سيمبوليك_وبجيكت_خطأ_باد_ساورك_بوندل": "symbolic.ObjectErrorBadSourceBundle",
    "سيمبوليك_وبجيكت_خطأ_باد_ماتش_O_وبجيكت": "symbolic.ObjectErrorBadMachOObject",
    "سيمبوليك_وبجيكت_خطأ_باد_واسم_وبجيكت": "symbolic.ObjectErrorBadWasmObject",
    "سيمبوليك_وبجيكت_خطأ_باد_يلف_وبجيكت": "symbolic.ObjectErrorBadElfObject",
    "سيمبوليك_وبجيكت_خطأ_ونسوبورتيد_وبجيكت": "symbolic.ObjectErrorUnsupportedObject",
    "سيمبوليك_وبجيكت_خطأ_ونكنون": "symbolic.ObjectErrorUnknown",
    "سيمبوليك_وبجيكت_لوكوب": "symbolic.ObjectLookup",
    "سيمبوليك_وبجيكت_لوكوب_تكرار_ديبوج_يدس": "symbolic.ObjectLookup.iter_debug_ids",
    "سيمبوليك_وبجيكت_لوكوب_تكرار_وبجيكتس": "symbolic.ObjectLookup.iter_objects",
    "سيمبوليك_وبجيكت_لوكوب_جد_وبجيكت": "symbolic.ObjectLookup.find_object",
    "سيمبوليك_وبجيكت_لوكوب_جلب_ديبوج_يدس": "symbolic.ObjectLookup.get_debug_ids",
    "سيمبوليك_وبجيكت_لوكوب_جلب_وبجيكت": "symbolic.ObjectLookup.get_object",
    "سيمبوليك_وبجيكت_ماك_سيمكاتش": "symbolic.Object.make_symcache",
    "سيمبوليك_وبجيكت_ماك_كفيكاتش": "symbolic.Object.make_cficache",
    "سيمبوليك_وتيلس_باس_ثراوغ_بوفيريد_ريدير": "symbolic.utils.PassThroughBufferedReader",
    "سيمبوليك_وتيلس_ديكود_نص": "symbolic.utils.decode_str",
    "سيمبوليك_وتيلس_ديكود_ويد": "symbolic.utils.decode_uuid",
    "سيمبوليك_وتيلس_روست_وبجيكت": "symbolic.utils.RustObject",
    "سيمبوليك_وتيلس_روستكال": "symbolic.utils.rustcall",
    "سيمبوليك_وتيلس_شريحة_ريدير": "symbolic.utils.SliceReader",
    "سيمبوليك_وتيلس_شريحة_ريدير_ريدابل": "symbolic.utils.SliceReader.readable",
    "سيمبوليك_وتيلس_شريحة_ريدير_ريدينتو": "symbolic.utils.SliceReader.readinto",
    "سيمبوليك_وتيلس_ماك_بوفيريد_شريحة_ريدير": "symbolic.utils.make_buffered_slice_reader",
    "سيمبوليك_وتيلس_ماك_ويد": "symbolic.utils.make_uuid",
    "سيمبوليك_وتيلس_ينكود_مسار": "symbolic.utils.encode_path",
    "سيمبوليك_وتيلس_ينكود_نص": "symbolic.utils.encode_str",
    "سيمبوليك_وتيلس_ينكود_ويد": "symbolic.utils.encode_uuid",
    "سيمبوليك_ونكنون": "symbolic.Unknown",
    "سيمبوليك_ونكنون_ارتش_خطأ": "symbolic.UnknownArchError",
    "سيمبوليك_ونكنون_لانجواج_خطأ": "symbolic.UnknownLanguageError",
    "سيمبوليك_ونكنون_ملف_فورمات_خطأ": "symbolic.UnknownFileFormatError",
    "سيمبوليك_ونكنون_وبجيكت_كيند_خطأ": "symbolic.UnknownObjectKindError",
    "سيمبوليك_ويد_مابينج": "symbolic.UuidMapping",
    "سيمبوليك_ويد_مابينج_فروم_بليست": "symbolic.UuidMapping.from_plist",
    "سيمبوليك_يد_فروم_بريكباد": "symbolic.id_from_breakpad",
    "سيمبوليك_يو_خطأ": "symbolic.IoError",
}

SYMBOLIC_CONSTS = {
    "سيمبوليك_سيمكاتش_سيمكاتش_لاتيست_فيرسيون": "symbolic.symcache.SYMCACHE_LATEST_VERSION",
    "سيمبوليك_سيمكاتش_لاتيست_فيرسيون": "symbolic.SYMCACHE_LATEST_VERSION",
    "سيمبوليك_كفي_كفيكاتش_لاتيست_فيرسيون": "symbolic.cfi.CFICACHE_LATEST_VERSION",
    "سيمبوليك_كفيكاتش_لاتيست_فيرسيون": "symbolic.CFICACHE_LATEST_VERSION",
    "سيمبوليك_يكسيبتيونس_TYPE_تشيكينج": "symbolic.exceptions.TYPE_CHECKING",
}

IMPORT_MODULES = ['symbolic', 'symbolic.cfi', 'symbolic.debuginfo', 'symbolic.exceptions', 'symbolic.symcache', 'symbolic.utils']
IMPORT_CHECK = r"(?<![\w.])(?:symbolic)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SYMBOLIC_HELP = [
    "# symbolic - مكتبة symbolic للغة APL",
]

_SYMBOLIC_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _symbolic_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SYMBOLIC_CONSTS:
        return SYMBOLIC_CONSTS[word]
    if word in SYMBOLIC_FUNCS:
        return SYMBOLIC_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SYMBOLIC_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SYMBOLIC_TOKEN.sub(_symbolic_replace, text)
