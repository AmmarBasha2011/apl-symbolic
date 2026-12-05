# مكتبة symbolic للغة APL

مكتبة symbolic للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `symbolic`.

## التثبيت

```
عمار مكتبة تحميل symbolic
```

أو من داخل مشروعك:

```apl
استورد symbolic
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `symbolic`، فلازم تكون متسطبة:

```
pip install symbolic
```

## الكلمات اللي بتضيفها

**132 عنصراً عربياً** (الدوال: 127، الثوابت: 5).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سيمبوليك_ارتش_جلب_يب_ريج_اسم` | `symbolic.arch_get_ip_reg_name` | دالة |
| `سيمبوليك_ارتش_هل_كنون` | `symbolic.arch_is_known` | دالة |
| `سيمبوليك_ارتشيف` | `symbolic.Archive` | دالة |
| `سيمبوليك_ارتشيف_افتح` | `symbolic.Archive.open` | دالة |
| `سيمبوليك_ارتشيف_تكرار_وبجيكتس` | `symbolic.Archive.iter_objects` | دالة |
| `سيمبوليك_ارتشيف_جلب_وبجيكت` | `symbolic.Archive.get_object` | دالة |
| `سيمبوليك_ارتشيف_فروم_بايتات` | `symbolic.Archive.from_bytes` | دالة |
| `سيمبوليك_بارس_ادر` | `symbolic.parse_addr` | دالة |
| `سيمبوليك_بارس_ديبوج_يد_خطأ` | `symbolic.ParseDebugIdError` | دالة |
| `سيمبوليك_بارس_ساورك_طبّق_خطأ` | `symbolic.ParseSourceMapError` | دالة |
| `سيمبوليك_بانيك` | `symbolic.Panic` | دالة |
| `سيمبوليك_بروجوارد_مابير` | `symbolic.ProguardMapper` | دالة |
| `سيمبوليك_بروجوارد_مابير_افتح` | `symbolic.ProguardMapper.open` | دالة |
| `سيمبوليك_بروجوارد_مابير_ريماب_فرام` | `symbolic.ProguardMapper.remap_frame` | دالة |
| `سيمبوليك_بروجوارد_مابير_ريماب_كلاس` | `symbolic.ProguardMapper.remap_class` | دالة |
| `سيمبوليك_بروجوارد_مابير_ريماب_ميثود` | `symbolic.ProguardMapper.remap_method` | دالة |
| `سيمبوليك_بك_سيمبول_طبّق` | `symbolic.BcSymbolMap` | دالة |
| `سيمبوليك_بك_سيمبول_طبّق_افتح` | `symbolic.BcSymbolMap.open` | دالة |
| `سيمبوليك_جافا_ستاك_فرام` | `symbolic.JavaStackFrame` | دالة |
| `سيمبوليك_جد_بيست_ينستروكتيون` | `symbolic.find_best_instruction` | دالة |
| `سيمبوليك_دوارف_خطأ` | `symbolic.DwarfError` | دالة |
| `سيمبوليك_دوارف_خطأ_كوروبتيد_بيانات` | `symbolic.DwarfErrorCorruptedData` | دالة |
| `سيمبوليك_دوارف_خطأ_ونكنون` | `symbolic.DwarfErrorUnknown` | دالة |
| `سيمبوليك_دوارف_خطأ_ونيكسبيكتيد_ينلين` | `symbolic.DwarfErrorUnexpectedInline` | دالة |
| `سيمبوليك_دوارف_خطأ_ينفاليد_ملف_ريف` | `symbolic.DwarfErrorInvalidFileRef` | دالة |
| `سيمبوليك_دوارف_خطأ_ينفاليد_ونيت_ريف` | `symbolic.DwarfErrorInvalidUnitRef` | دالة |
| `سيمبوليك_دوارف_خطأ_ينفيرتيد_فونكتيون_مدى` | `symbolic.DwarfErrorInvertedFunctionRange` | دالة |
| `سيمبوليك_ديبوجينفو_وبجيكت_ريف` | `symbolic.debuginfo.ObjectRef` | دالة |
| `سيمبوليك_ساورك_طبّق_توكين_طابق` | `symbolic.SourceMapTokenMatch` | دالة |
| `سيمبوليك_ساورك_طبّق_ذاكرة_مؤقتة` | `symbolic.SourceMapCache` | دالة |
| `سيمبوليك_ساورك_طبّق_ذاكرة_مؤقتة_توكين` | `symbolic.SourceMapCacheToken` | دالة |
| `سيمبوليك_ساورك_طبّق_ذاكرة_مؤقتة_فروم_بايتات` | `symbolic.SourceMapCache.from_bytes` | دالة |
| `سيمبوليك_ساورك_طبّق_ذاكرة_مؤقتة_لوكوب` | `symbolic.SourceMapCache.lookup` | دالة |
| `سيمبوليك_ساورك_طبّق_عرض` | `symbolic.SourceMapView` | دالة |
| `سيمبوليك_ساورك_طبّق_عرض_تكرار_ساورسيس` | `symbolic.SourceMapView.iter_sources` | دالة |
| `سيمبوليك_ساورك_طبّق_عرض_جلب_ساورسيفيو` | `symbolic.SourceMapView.get_sourceview` | دالة |
| `سيمبوليك_ساورك_طبّق_عرض_جلب_ساورك_اسم` | `symbolic.SourceMapView.get_source_name` | دالة |
| `سيمبوليك_ساورك_طبّق_عرض_جلب_ساورك_كونتينتس` | `symbolic.SourceMapView.get_source_contents` | دالة |
| `سيمبوليك_ساورك_طبّق_عرض_فروم_جسون_بايتات` | `symbolic.SourceMapView.from_json_bytes` | دالة |
| `سيمبوليك_ساورك_طبّق_عرض_لوكوب` | `symbolic.SourceMapView.lookup` | دالة |
| `سيمبوليك_ساورك_عرض` | `symbolic.SourceView` | دالة |
| `سيمبوليك_ساورك_عرض_جلب_ساورك` | `symbolic.SourceView.get_source` | دالة |
| `سيمبوليك_ساورك_عرض_فروم_بايتات` | `symbolic.SourceView.from_bytes` | دالة |
| `سيمبوليك_ساورك_لوكاتيون` | `symbolic.SourceLocation` | دالة |
| `سيمبوليك_ستريب_كومون_مسار_بريفيكس` | `symbolic.strip_common_path_prefix` | دالة |
| `سيمبوليك_سيم_ذاكرة_مؤقتة` | `symbolic.SymCache` | دالة |
| `سيمبوليك_سيم_ذاكرة_مؤقتة_افتح` | `symbolic.SymCache.open` | دالة |
| `سيمبوليك_سيم_ذاكرة_مؤقتة_افتح_تدفق` | `symbolic.SymCache.open_stream` | دالة |
| `سيمبوليك_سيم_ذاكرة_مؤقتة_خطأ` | `symbolic.SymCacheError` | دالة |
| `سيمبوليك_سيم_ذاكرة_مؤقتة_خطأ_اكتب_فيليد` | `symbolic.SymCacheErrorWriteFailed` | دالة |
| `سيمبوليك_سيم_ذاكرة_مؤقتة_خطأ_باد_ديبوج_ملف` | `symbolic.SymCacheErrorBadDebugFile` | دالة |
| `سيمبوليك_سيم_ذاكرة_مؤقتة_خطأ_باد_ذاكرة_مؤقتة_ملف` | `symbolic.SymCacheErrorBadCacheFile` | دالة |
| `سيمبوليك_سيم_ذاكرة_مؤقتة_خطأ_باد_سيجمينت` | `symbolic.SymCacheErrorBadSegment` | دالة |
| `سيمبوليك_سيم_ذاكرة_مؤقتة_خطأ_باد_ملف_ماجيك` | `symbolic.SymCacheErrorBadFileMagic` | دالة |
| `سيمبوليك_سيم_ذاكرة_مؤقتة_خطأ_باد_ملف_هيدير` | `symbolic.SymCacheErrorBadFileHeader` | دالة |
| `سيمبوليك_سيم_ذاكرة_مؤقتة_خطأ_تو_كثير_قيم` | `symbolic.SymCacheErrorTooManyValues` | دالة |
| `سيمبوليك_سيم_ذاكرة_مؤقتة_خطأ_قيمة_تو_لارج` | `symbolic.SymCacheErrorValueTooLarge` | دالة |
| `سيمبوليك_سيم_ذاكرة_مؤقتة_خطأ_ميسينج_ديبوج_سيكتيون` | `symbolic.SymCacheErrorMissingDebugSection` | دالة |
| `سيمبوليك_سيم_ذاكرة_مؤقتة_خطأ_ميسينج_ديبوج_معلومات` | `symbolic.SymCacheErrorMissingDebugInfo` | دالة |
| `سيمبوليك_سيم_ذاكرة_مؤقتة_خطأ_ونسوبورتيد_ديبوج_كيند` | `symbolic.SymCacheErrorUnsupportedDebugKind` | دالة |
| `سيمبوليك_سيم_ذاكرة_مؤقتة_خطأ_ونسوبورتيد_فيرسيون` | `symbolic.SymCacheErrorUnsupportedVersion` | دالة |
| `سيمبوليك_سيم_ذاكرة_مؤقتة_خطأ_ونكنون` | `symbolic.SymCacheErrorUnknown` | دالة |
| `سيمبوليك_سيم_ذاكرة_مؤقتة_فروم_بايتات` | `symbolic.SymCache.from_bytes` | دالة |
| `سيمبوليك_سيم_ذاكرة_مؤقتة_فروم_وبجيكت` | `symbolic.SymCache.from_object` | دالة |
| `سيمبوليك_سيم_ذاكرة_مؤقتة_فرّغ_ينتو` | `symbolic.SymCache.dump_into` | دالة |
| `سيمبوليك_سيم_ذاكرة_مؤقتة_لوكوب` | `symbolic.SymCache.lookup` | دالة |
| `سيمبوليك_سيمبوليك_خطأ` | `symbolic.SymbolicError` | دالة |
| `سيمبوليك_كفي_خطأ` | `symbolic.CfiError` | دالة |
| `سيمبوليك_كفي_خطأ_اكتب_خطأ` | `symbolic.CfiErrorWriteError` | دالة |
| `سيمبوليك_كفي_خطأ_باد_ديبوج_معلومات` | `symbolic.CfiErrorBadDebugInfo` | دالة |
| `سيمبوليك_كفي_خطأ_باد_ملف_ماجيك` | `symbolic.CfiErrorBadFileMagic` | دالة |
| `سيمبوليك_كفي_خطأ_ميسينج_ديبوج_معلومات` | `symbolic.CfiErrorMissingDebugInfo` | دالة |
| `سيمبوليك_كفي_خطأ_ونسوبورتيد_ارتش` | `symbolic.CfiErrorUnsupportedArch` | دالة |
| `سيمبوليك_كفي_خطأ_ونسوبورتيد_ديبوج_فورمات` | `symbolic.CfiErrorUnsupportedDebugFormat` | دالة |
| `سيمبوليك_كفي_خطأ_ونكنون` | `symbolic.CfiErrorUnknown` | دالة |
| `سيمبوليك_كفي_خطأ_ينفاليد_ادريس` | `symbolic.CfiErrorInvalidAddress` | دالة |
| `سيمبوليك_كفي_ذاكرة_مؤقتة` | `symbolic.CfiCache` | دالة |
| `سيمبوليك_كفي_ذاكرة_مؤقتة_افتح` | `symbolic.CfiCache.open` | دالة |
| `سيمبوليك_كفي_ذاكرة_مؤقتة_افتح_تدفق` | `symbolic.CfiCache.open_stream` | دالة |
| `سيمبوليك_كفي_ذاكرة_مؤقتة_اكتب_إلى` | `symbolic.CfiCache.write_to` | دالة |
| `سيمبوليك_كفي_ذاكرة_مؤقتة_فروم_وبجيكت` | `symbolic.CfiCache.from_object` | دالة |
| `سيمبوليك_كومون_مسار_اربط` | `symbolic.common_path_join` | دالة |
| `سيمبوليك_نو_خطأ` | `symbolic.NoError` | دالة |
| `سيمبوليك_نورماليز_ارتش` | `symbolic.normalize_arch` | دالة |
| `سيمبوليك_نورماليز_ديبوج_يد` | `symbolic.normalize_debug_id` | دالة |
| `سيمبوليك_نورماليز_كود_يد` | `symbolic.normalize_code_id` | دالة |
| `سيمبوليك_وبجيكت` | `symbolic.Object` | دالة |
| `سيمبوليك_وبجيكت_خطأ` | `symbolic.ObjectError` | دالة |
| `سيمبوليك_وبجيكت_خطأ_باد_بدب_وبجيكت` | `symbolic.ObjectErrorBadPdbObject` | دالة |
| `سيمبوليك_وبجيكت_خطأ_باد_بريكباد_وبجيكت` | `symbolic.ObjectErrorBadBreakpadObject` | دالة |
| `سيمبوليك_وبجيكت_خطأ_باد_بي_وبجيكت` | `symbolic.ObjectErrorBadPeObject` | دالة |
| `سيمبوليك_وبجيكت_خطأ_باد_ساورك_بوندل` | `symbolic.ObjectErrorBadSourceBundle` | دالة |
| `سيمبوليك_وبجيكت_خطأ_باد_ماتش_O_وبجيكت` | `symbolic.ObjectErrorBadMachOObject` | دالة |
| `سيمبوليك_وبجيكت_خطأ_باد_واسم_وبجيكت` | `symbolic.ObjectErrorBadWasmObject` | دالة |
| `سيمبوليك_وبجيكت_خطأ_باد_يلف_وبجيكت` | `symbolic.ObjectErrorBadElfObject` | دالة |
| `سيمبوليك_وبجيكت_خطأ_ونسوبورتيد_وبجيكت` | `symbolic.ObjectErrorUnsupportedObject` | دالة |
| `سيمبوليك_وبجيكت_خطأ_ونكنون` | `symbolic.ObjectErrorUnknown` | دالة |
| `سيمبوليك_وبجيكت_لوكوب` | `symbolic.ObjectLookup` | دالة |
| `سيمبوليك_وبجيكت_لوكوب_تكرار_ديبوج_يدس` | `symbolic.ObjectLookup.iter_debug_ids` | دالة |
| `سيمبوليك_وبجيكت_لوكوب_تكرار_وبجيكتس` | `symbolic.ObjectLookup.iter_objects` | دالة |
| `سيمبوليك_وبجيكت_لوكوب_جد_وبجيكت` | `symbolic.ObjectLookup.find_object` | دالة |
| `سيمبوليك_وبجيكت_لوكوب_جلب_ديبوج_يدس` | `symbolic.ObjectLookup.get_debug_ids` | دالة |
| `سيمبوليك_وبجيكت_لوكوب_جلب_وبجيكت` | `symbolic.ObjectLookup.get_object` | دالة |
| `سيمبوليك_وبجيكت_ماك_سيمكاتش` | `symbolic.Object.make_symcache` | دالة |
| `سيمبوليك_وبجيكت_ماك_كفيكاتش` | `symbolic.Object.make_cficache` | دالة |
| `سيمبوليك_وتيلس_باس_ثراوغ_بوفيريد_ريدير` | `symbolic.utils.PassThroughBufferedReader` | دالة |
| `سيمبوليك_وتيلس_ديكود_نص` | `symbolic.utils.decode_str` | دالة |
| `سيمبوليك_وتيلس_ديكود_ويد` | `symbolic.utils.decode_uuid` | دالة |
| `سيمبوليك_وتيلس_روست_وبجيكت` | `symbolic.utils.RustObject` | دالة |
| `سيمبوليك_وتيلس_روستكال` | `symbolic.utils.rustcall` | دالة |
| `سيمبوليك_وتيلس_شريحة_ريدير` | `symbolic.utils.SliceReader` | دالة |
| `سيمبوليك_وتيلس_شريحة_ريدير_ريدابل` | `symbolic.utils.SliceReader.readable` | دالة |
| `سيمبوليك_وتيلس_شريحة_ريدير_ريدينتو` | `symbolic.utils.SliceReader.readinto` | دالة |
| `سيمبوليك_وتيلس_ماك_بوفيريد_شريحة_ريدير` | `symbolic.utils.make_buffered_slice_reader` | دالة |
| `سيمبوليك_وتيلس_ماك_ويد` | `symbolic.utils.make_uuid` | دالة |
| `سيمبوليك_وتيلس_ينكود_مسار` | `symbolic.utils.encode_path` | دالة |
| `سيمبوليك_وتيلس_ينكود_نص` | `symbolic.utils.encode_str` | دالة |
| `سيمبوليك_وتيلس_ينكود_ويد` | `symbolic.utils.encode_uuid` | دالة |
| `سيمبوليك_ونكنون` | `symbolic.Unknown` | دالة |
| `سيمبوليك_ونكنون_ارتش_خطأ` | `symbolic.UnknownArchError` | دالة |
| `سيمبوليك_ونكنون_لانجواج_خطأ` | `symbolic.UnknownLanguageError` | دالة |
| `سيمبوليك_ونكنون_ملف_فورمات_خطأ` | `symbolic.UnknownFileFormatError` | دالة |
| `سيمبوليك_ونكنون_وبجيكت_كيند_خطأ` | `symbolic.UnknownObjectKindError` | دالة |
| `سيمبوليك_ويد_مابينج` | `symbolic.UuidMapping` | دالة |
| `سيمبوليك_ويد_مابينج_فروم_بليست` | `symbolic.UuidMapping.from_plist` | دالة |
| `سيمبوليك_يد_فروم_بريكباد` | `symbolic.id_from_breakpad` | دالة |
| `سيمبوليك_يو_خطأ` | `symbolic.IoError` | دالة |
| `سيمبوليك_سيمكاتش_سيمكاتش_لاتيست_فيرسيون` | `symbolic.symcache.SYMCACHE_LATEST_VERSION` | ثابت |
| `سيمبوليك_سيمكاتش_لاتيست_فيرسيون` | `symbolic.SYMCACHE_LATEST_VERSION` | ثابت |
| `سيمبوليك_كفي_كفيكاتش_لاتيست_فيرسيون` | `symbolic.cfi.CFICACHE_LATEST_VERSION` | ثابت |
| `سيمبوليك_كفيكاتش_لاتيست_فيرسيون` | `symbolic.CFICACHE_LATEST_VERSION` | ثابت |
| `سيمبوليك_يكسيبتيونس_TYPE_تشيكينج` | `symbolic.exceptions.TYPE_CHECKING` | ثابت |
