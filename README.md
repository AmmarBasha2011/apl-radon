# مكتبة radon للغة APL

مقاييس تعقيد الشيفرة. كلمات عربية للغة APL تلف حزمة Python الحقيقية `radon`.

## التثبيت

```
عمار مكتبة تحميل radon
```

أو من داخل مشروعك:

```apl
استورد radon
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `radon`، فلازم تكون متسطبة:

```
pip install radon
```

## الكلمات اللي بتضيفها

**125 عنصراً عربياً** (الدوال: 100، الثوابت: 25).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `رادون_راو_اناليز` | `radon.raw.analyze` | دالة |
| `رادون_راو_مودول` | `radon.raw.Module` | دالة |
| `رادون_راو_يس_سينجل_توكين` | `radon.raw.is_single_token` | دالة |
| `رادون_فيسيتورس_فونكتيون` | `radon.visitors.Function` | دالة |
| `رادون_فيسيتورس_كلاس` | `radon.visitors.Class` | دالة |
| `رادون_فيسيتورس_كود_2_است` | `radon.visitors.code2ast` | دالة |
| `رادون_فيسيتورس_كود_فيسيتور` | `radon.visitors.CodeVisitor` | دالة |
| `رادون_فيسيتورس_كود_فيسيتور_جلب_اسم` | `radon.visitors.CodeVisitor.get_name` | دالة |
| `رادون_فيسيتورس_كود_فيسيتور_فروم_است` | `radon.visitors.CodeVisitor.from_ast` | دالة |
| `رادون_فيسيتورس_كود_فيسيتور_فروم_كود` | `radon.visitors.CodeVisitor.from_code` | دالة |
| `رادون_فيسيتورس_كومبليكسيتي_فيسيتور` | `radon.visitors.ComplexityVisitor` | دالة |
| `رادون_فيسيتورس_كومبليكسيتي_فيسيتور_جينيريك_فيسيت` | `radon.visitors.ComplexityVisitor.generic_visit` | دالة |
| `رادون_فيسيتورس_كومبليكسيتي_فيسيتور_فيسيت_اسيرت` | `radon.visitors.ComplexityVisitor.visit_Assert` | دالة |
| `رادون_فيسيتورس_كومبليكسيتي_فيسيتور_فيسيت_اسينك_فونكتيون_ديف` | `radon.visitors.ComplexityVisitor.visit_AsyncFunctionDef` | دالة |
| `رادون_فيسيتورس_كومبليكسيتي_فيسيتور_فيسيت_فونكتيون_ديف` | `radon.visitors.ComplexityVisitor.visit_FunctionDef` | دالة |
| `رادون_فيسيتورس_كومبليكسيتي_فيسيتور_فيسيت_كلاس_ديف` | `radon.visitors.ComplexityVisitor.visit_ClassDef` | دالة |
| `رادون_فيسيتورس_هالستيد_فيسيتور` | `radon.visitors.HalsteadVisitor` | دالة |
| `رادون_فيسيتورس_هالستيد_فيسيتور_ديسباتش` | `radon.visitors.HalsteadVisitor.dispatch` | دالة |
| `رادون_فيسيتورس_هالستيد_فيسيتور_فيسيت_اسينك_فونكتيون_ديف` | `radon.visitors.HalsteadVisitor.visit_AsyncFunctionDef` | دالة |
| `رادون_فيسيتورس_هالستيد_فيسيتور_فيسيت_اوج_اسيجن` | `radon.visitors.HalsteadVisitor.visit_AugAssign` | دالة |
| `رادون_فيسيتورس_هالستيد_فيسيتور_فيسيت_فونكتيون_ديف` | `radon.visitors.HalsteadVisitor.visit_FunctionDef` | دالة |
| `رادون_كلي_إعداد` | `radon.cli.Config` | دالة |
| `رادون_كلي_إعداد_فروم_فونكتيون` | `radon.cli.Config.from_function` | دالة |
| `رادون_كلي_اوتستريم` | `radon.cli.outstream` | دالة |
| `رادون_كلي_تولس_تكرار_فيليناميس` | `radon.cli.tools.iter_filenames` | دالة |
| `رادون_كلي_تولس_جلب_ريميدياتيون_بوينتس` | `radon.cli.tools.get_remediation_points` | دالة |
| `رادون_كلي_تولس_جلب_فينجيربرينت` | `radon.cli.tools.get_fingerprint` | دالة |
| `رادون_كلي_تولس_جلب_كونتينت` | `radon.cli.tools.get_content` | دالة |
| `رادون_كلي_تولس_راو_إلى_قاموس` | `radon.cli.tools.raw_to_dict` | دالة |
| `رادون_كلي_تولس_ستريب_يبيثون` | `radon.cli.tools.strip_ipython` | دالة |
| `رادون_كلي_تولس_صفّي_اوت` | `radon.cli.tools.filter_out` | دالة |
| `رادون_كلي_تولس_فورمات_ك_يسوي` | `radon.cli.tools.format_cc_issue` | دالة |
| `رادون_كلي_تولس_قاموس_إلى_كسمل` | `radon.cli.tools.dict_to_xml` | دالة |
| `رادون_كلي_تولس_قاموس_إلى_كوديكليمات_يسويس` | `radon.cli.tools.dict_to_codeclimate_issues` | دالة |
| `رادون_كلي_تولس_قاموس_إلى_مد` | `radon.cli.tools.dict_to_md` | دالة |
| `رادون_كلي_تولس_ك_إلى_تيرمينال` | `radon.cli.tools.cc_to_terminal` | دالة |
| `رادون_كلي_تولس_ك_إلى_قاموس` | `radon.cli.tools.cc_to_dict` | دالة |
| `رادون_كلي_تولس_يكسبلور_ديريكتوريس` | `radon.cli.tools.explore_directories` | دالة |
| `رادون_كلي_راو` | `radon.cli.raw` | دالة |
| `رادون_كلي_سجل` | `radon.cli.log` | دالة |
| `رادون_كلي_سجل_خطأ` | `radon.cli.log_error` | دالة |
| `رادون_كلي_سجل_قائمة` | `radon.cli.log_list` | دالة |
| `رادون_كلي_سجل_نتيجة` | `radon.cli.log_result` | دالة |
| `رادون_كلي_ك` | `radon.cli.cc` | دالة |
| `رادون_كلي_كولورس_كولور_ينابليد` | `radon.cli.colors.color_enabled` | دالة |
| `رادون_كلي_ملف_إعداد` | `radon.cli.FileConfig` | دالة |
| `رادون_كلي_ملف_إعداد_تومل_إعداد` | `radon.cli.FileConfig.toml_config` | دالة |
| `رادون_كلي_ملف_إعداد_جلب_قيمة` | `radon.cli.FileConfig.get_value` | دالة |
| `رادون_كلي_ملف_إعداد_ملف_إعداد` | `radon.cli.FileConfig.file_config` | دالة |
| `رادون_كلي_مي` | `radon.cli.mi` | دالة |
| `رادون_كلي_هارفيست_CC_هارفيستير` | `radon.cli.harvest.CCHarvester` | دالة |
| `رادون_كلي_هارفيست_CC_هارفيستير_إلى_تيرمينال` | `radon.cli.harvest.CCHarvester.to_terminal` | دالة |
| `رادون_كلي_هارفيست_CC_هارفيستير_اس_جسون` | `radon.cli.harvest.CCHarvester.as_json` | دالة |
| `رادون_كلي_هارفيست_CC_هارفيستير_اس_كسمل` | `radon.cli.harvest.CCHarvester.as_xml` | دالة |
| `رادون_كلي_هارفيست_CC_هارفيستير_اس_كوديكليمات_يسويس` | `radon.cli.harvest.CCHarvester.as_codeclimate_issues` | دالة |
| `رادون_كلي_هارفيست_CC_هارفيستير_اس_مد` | `radon.cli.harvest.CCHarvester.as_md` | دالة |
| `رادون_كلي_هارفيست_CC_هارفيستير_جوبل` | `radon.cli.harvest.CCHarvester.gobble` | دالة |
| `رادون_كلي_هارفيست_HC_هارفيستير` | `radon.cli.harvest.HCHarvester` | دالة |
| `رادون_كلي_هارفيست_HC_هارفيستير_إلى_تيرمينال` | `radon.cli.harvest.HCHarvester.to_terminal` | دالة |
| `رادون_كلي_هارفيست_HC_هارفيستير_اس_جسون` | `radon.cli.harvest.HCHarvester.as_json` | دالة |
| `رادون_كلي_هارفيست_HC_هارفيستير_جوبل` | `radon.cli.harvest.HCHarvester.gobble` | دالة |
| `رادون_كلي_هارفيست_MI_هارفيستير` | `radon.cli.harvest.MIHarvester` | دالة |
| `رادون_كلي_هارفيست_MI_هارفيستير_إلى_تيرمينال` | `radon.cli.harvest.MIHarvester.to_terminal` | دالة |
| `رادون_كلي_هارفيست_MI_هارفيستير_اس_جسون` | `radon.cli.harvest.MIHarvester.as_json` | دالة |
| `رادون_كلي_هارفيست_MI_هارفيستير_اس_كسمل` | `radon.cli.harvest.MIHarvester.as_xml` | دالة |
| `رادون_كلي_هارفيست_MI_هارفيستير_جوبل` | `radon.cli.harvest.MIHarvester.gobble` | دالة |
| `رادون_كلي_هارفيست_راو_هارفيستير` | `radon.cli.harvest.RawHarvester` | دالة |
| `رادون_كلي_هارفيست_راو_هارفيستير_إلى_تيرمينال` | `radon.cli.harvest.RawHarvester.to_terminal` | دالة |
| `رادون_كلي_هارفيست_راو_هارفيستير_اس_كسمل` | `radon.cli.harvest.RawHarvester.as_xml` | دالة |
| `رادون_كلي_هارفيست_راو_هارفيستير_جوبل` | `radon.cli.harvest.RawHarvester.gobble` | دالة |
| `رادون_كلي_هارفيست_هارفيستير` | `radon.cli.harvest.Harvester` | دالة |
| `رادون_كلي_هارفيست_هارفيستير_إلى_تيرمينال` | `radon.cli.harvest.Harvester.to_terminal` | دالة |
| `رادون_كلي_هارفيست_هارفيستير_اس_جسون` | `radon.cli.harvest.Harvester.as_json` | دالة |
| `رادون_كلي_هارفيست_هارفيستير_اس_كسمل` | `radon.cli.harvest.Harvester.as_xml` | دالة |
| `رادون_كلي_هارفيست_هارفيستير_اس_كوديكليمات_يسويس` | `radon.cli.harvest.Harvester.as_codeclimate_issues` | دالة |
| `رادون_كلي_هارفيست_هارفيستير_اس_مد` | `radon.cli.harvest.Harvester.as_md` | دالة |
| `رادون_كلي_هارفيست_هارفيستير_جوبل` | `radon.cli.harvest.Harvester.gobble` | دالة |
| `رادون_كلي_هارفيست_هارفيستير_شغّل` | `radon.cli.harvest.Harvester.run` | دالة |
| `رادون_كلي_هارفيست_هال_ريبورت_إلى_تيرمينال` | `radon.cli.harvest.hal_report_to_terminal` | دالة |
| `رادون_كلي_هال` | `radon.cli.hal` | دالة |
| `رادون_كومبليكسيتي_أضف_ينير_بلوكس` | `radon.complexity.add_inner_blocks` | دالة |
| `رادون_كومبليكسيتي_ك_رانك` | `radon.complexity.cc_rank` | دالة |
| `رادون_كومبليكسيتي_ك_فيسيت` | `radon.complexity.cc_visit` | دالة |
| `رادون_كومبليكسيتي_ك_فيسيت_است` | `radon.complexity.cc_visit_ast` | دالة |
| `رادون_كومبليكسيتي_متوسط_كومبليكسيتي` | `radon.complexity.average_complexity` | دالة |
| `رادون_كومبليكسيتي_مرتب_ريسولتس` | `radon.complexity.sorted_results` | دالة |
| `رادون_كونتريب_فلاك_8_فلاك_8_تشيكير` | `radon.contrib.flake8.Flake8Checker` | دالة |
| `رادون_كونتريب_فلاك_8_فلاك_8_تشيكير_أضف_خيارات` | `radon.contrib.flake8.Flake8Checker.add_options` | دالة |
| `رادون_كونتريب_فلاك_8_فلاك_8_تشيكير_بارس_خيارات` | `radon.contrib.flake8.Flake8Checker.parse_options` | دالة |
| `رادون_كونتريب_فلاك_8_فلاك_8_تشيكير_شغّل` | `radon.contrib.flake8.Flake8Checker.run` | دالة |
| `رادون_ميتريكس_مي_باراميتيرس` | `radon.metrics.mi_parameters` | دالة |
| `رادون_ميتريكس_مي_رانك` | `radon.metrics.mi_rank` | دالة |
| `رادون_ميتريكس_مي_فيسيت` | `radon.metrics.mi_visit` | دالة |
| `رادون_ميتريكس_مي_كومبوت` | `radon.metrics.mi_compute` | دالة |
| `رادون_ميتريكس_ه_فيسيت` | `radon.metrics.h_visit` | دالة |
| `رادون_ميتريكس_ه_فيسيت_است` | `radon.metrics.h_visit_ast` | دالة |
| `رادون_ميتريكس_هالستيد` | `radon.metrics.Halstead` | دالة |
| `رادون_ميتريكس_هالستيد_ريبورت` | `radon.metrics.HalsteadReport` | دالة |
| `رادون_ميتريكس_هالستيد_فيسيتور_ريبورت` | `radon.metrics.halstead_visitor_report` | دالة |
| `رادون_مين` | `radon.main` | دالة |
| `رادون_راو_EM` | `radon.raw.EM` | ثابت |
| `رادون_راو_NL` | `radon.raw.NL` | ثابت |
| `رادون_راو_OP` | `radon.raw.OP` | ثابت |
| `رادون_راو_كومينت` | `radon.raw.COMMENT` | ثابت |
| `رادون_راو_نيولين` | `radon.raw.NEWLINE` | ثابت |
| `رادون_كلي_RED` | `radon.cli.RED` | ثابت |
| `رادون_كلي_RESET` | `radon.cli.RESET` | ثابت |
| `رادون_كلي_إعداد_سيكتيون_NAME` | `radon.cli.CONFIG_SECTION_NAME` | ثابت |
| `رادون_كلي_بريغت` | `radon.cli.BRIGHT` | ثابت |
| `رادون_كلي_تولس_RESET` | `radon.cli.tools.RESET` | ثابت |
| `رادون_كلي_تولس_بريغت` | `radon.cli.tools.BRIGHT` | ثابت |
| `رادون_كلي_تولس_تيمبلات` | `radon.cli.tools.TEMPLATE` | ثابت |
| `رادون_كلي_تولس_سوبورتس_IPYNB` | `radon.cli.tools.SUPPORTS_IPYNB` | ثابت |
| `رادون_كلي_تومليب_بريسينت` | `radon.cli.TOMLLIB_PRESENT` | ثابت |
| `رادون_كلي_كولورس_CYAN` | `radon.cli.colors.CYAN` | ثابت |
| `رادون_كلي_كولورس_GREEN` | `radon.cli.colors.GREEN` | ثابت |
| `رادون_كلي_كولورس_RED` | `radon.cli.colors.RED` | ثابت |
| `رادون_كلي_كولورس_RESET` | `radon.cli.colors.RESET` | ثابت |
| `رادون_كلي_كولورس_WHITE` | `radon.cli.colors.WHITE` | ثابت |
| `رادون_كلي_كولورس_بريغت` | `radon.cli.colors.BRIGHT` | ثابت |
| `رادون_كلي_كولورس_تيمبلات` | `radon.cli.colors.TEMPLATE` | ثابت |
| `رادون_كلي_كولورس_ماجينتا` | `radon.cli.colors.MAGENTA` | ثابت |
| `رادون_كلي_كولورس_يلو` | `radon.cli.colors.YELLOW` | ثابت |
| `رادون_كلي_هارفيست_RESET` | `radon.cli.harvest.RESET` | ثابت |
| `رادون_كلي_هارفيست_سوبورتس_IPYNB` | `radon.cli.harvest.SUPPORTS_IPYNB` | ثابت |
