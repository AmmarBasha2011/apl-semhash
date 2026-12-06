# مكتبة semhash للغة APL

مكتبة semhash للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `semhash`.

## التثبيت

```
عمار مكتبة تحميل semhash
```

أو من داخل مشروعك:

```apl
استورد semhash
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `semhash`، فلازم تكون متسطبة:

```
pip install semhash
```

## الكلمات اللي بتضيفها

**39 عنصراً عربياً** (الدوال: 35، الثوابت: 4).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سيمهاش_داتاموديلس_دوبليكات_ريكورد` | `semhash.datamodels.DuplicateRecord` | دالة |
| `سيمهاش_داتاموديلس_ديدوبليكاتيون_نتيجة` | `semhash.datamodels.DeduplicationResult` | دالة |
| `سيمهاش_داتاموديلس_ديدوبليكاتيون_نتيجة_جلب_ليست_سيميلار_فروم_دوبليكاتيس` | `semhash.datamodels.DeduplicationResult.get_least_similar_from_duplicates` | دالة |
| `سيمهاش_داتاموديلس_ديدوبليكاتيون_نتيجة_ريثريشولد` | `semhash.datamodels.DeduplicationResult.rethreshold` | دالة |
| `سيمهاش_داتاموديلس_ديدوبليكاتيون_نتيجة_سيليكتيد_ويث_دوبليكاتيس` | `semhash.datamodels.DeduplicationResult.selected_with_duplicates` | دالة |
| `سيمهاش_داتاموديلس_سيليكتيد_ويث_دوبليكاتيس` | `semhash.datamodels.SelectedWithDuplicates` | دالة |
| `سيمهاش_داتاموديلس_صفّي_نتيجة` | `semhash.datamodels.FilterResult` | دالة |
| `سيمهاش_ريكوردس_احذف_يكساكت_دوبليكاتيس` | `semhash.records.remove_exact_duplicates` | دالة |
| `سيمهاش_ريكوردس_بريبار_ريكوردس` | `semhash.records.prepare_records` | دالة |
| `سيمهاش_ريكوردس_جمّع_ريكوردس_حسب_مفتاح` | `semhash.records.group_records_by_key` | دالة |
| `سيمهاش_ريكوردس_طبّق_ديدوبليكاتيون_نتيجة_إلى_سترينجس` | `semhash.records.map_deduplication_result_to_strings` | دالة |
| `سيمهاش_ريكوردس_فاليدات_كولومنس` | `semhash.records.validate_columns` | دالة |
| `سيمهاش_ريكوردس_قاموس_إلى_نص` | `semhash.records.dict_to_string` | دالة |
| `سيمهاش_سيمهاش_سيم_هاش` | `semhash.semhash.SemHash` | دالة |
| `سيمهاش_سيمهاش_سيم_هاش_جد_ريبريسينتاتيف` | `semhash.semhash.SemHash.find_representative` | دالة |
| `سيمهاش_سيمهاش_سيم_هاش_ديدوبليكات` | `semhash.semhash.SemHash.deduplicate` | دالة |
| `سيمهاش_سيمهاش_سيم_هاش_سيلف_جد_ريبريسينتاتيف` | `semhash.semhash.SemHash.self_find_representative` | دالة |
| `سيمهاش_سيمهاش_سيم_هاش_سيلف_ديدوبليكات` | `semhash.semhash.SemHash.self_deduplicate` | دالة |
| `سيمهاش_سيمهاش_سيم_هاش_سيلف_صفّي_اوتليرس` | `semhash.semhash.SemHash.self_filter_outliers` | دالة |
| `سيمهاش_سيمهاش_سيم_هاش_صفّي_اوتليرس` | `semhash.semhash.SemHash.filter_outliers` | دالة |
| `سيمهاش_سيمهاش_سيم_هاش_فروم_ريكوردس` | `semhash.semhash.SemHash.from_records` | دالة |
| `سيمهاش_سيمهاش_سيم_هاش_فروم_يمبيدينجس` | `semhash.semhash.SemHash.from_embeddings` | دالة |
| `سيمهاش_فهرس_فهرس` | `semhash.index.Index` | دالة |
| `سيمهاش_فهرس_فهرس_فروم_فيكتورس_اند_عناصر` | `semhash.index.Index.from_vectors_and_items` | دالة |
| `سيمهاش_فهرس_فهرس_كويري_توب_ك` | `semhash.index.Index.query_top_k` | دالة |
| `سيمهاش_فهرس_فهرس_كويري_ثريشولد` | `semhash.index.Index.query_threshold` | دالة |
| `سيمهاش_وتيلس_إلى_فروزينديكت` | `semhash.utils.to_frozendict` | دالة |
| `سيمهاش_وتيلس_سيليكت_كانونيكالس` | `semhash.utils.select_canonicals` | دالة |
| `سيمهاش_وتيلس_فيتوريز` | `semhash.utils.featurize` | دالة |
| `سيمهاش_وتيلس_كومبوت_كانديدات_حد` | `semhash.utils.compute_candidate_limit` | دالة |
| `سيمهاش_وتيلس_كويرك_قيمة` | `semhash.utils.coerce_value` | دالة |
| `سيمهاش_وتيلس_ماك_هاشابل` | `semhash.utils.make_hashable` | دالة |
| `سيمهاش_وتيلس_نورماليز` | `semhash.utils.normalize` | دالة |
| `سيمهاش_وتيلس_ينكودير` | `semhash.utils.Encoder` | دالة |
| `سيمهاش_وتيلس_ينكودير_ينكود` | `semhash.utils.Encoder.encode` | دالة |
| `سيمهاش_فهرس_MAX_نيغبورس` | `semhash.index.MAX_NEIGHBORS` | ثابت |
| `سيمهاش_فهرس_نيغبورس_PER_QUERY` | `semhash.index.NEIGHBORS_PER_QUERY` | ثابت |
| `سيمهاش_وتيلس_MAX_نيغبورس` | `semhash.utils.MAX_NEIGHBORS` | ثابت |
| `سيمهاش_وتيلس_نيغبورس_PER_QUERY` | `semhash.utils.NEIGHBORS_PER_QUERY` | ثابت |
