Last updated: 2026-12-04

# مكتبة pyoxigraph للغة APL

مكتبة pyoxigraph للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pyoxigraph`.

## التثبيت

```
عمار مكتبة تحميل pyoxigraph
```

أو من داخل مشروعك:

```apl
استورد pyoxigraph
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pyoxigraph`، فلازم تكون متسطبة:

```
pip install pyoxigraph
```

## الكلمات اللي بتضيفها

**57 عنصراً عربياً** (الدوال: 57، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيوكسيجراف_أساس_ديريكتيون` | `pyoxigraph.BaseDirection` | دالة |
| `بيوكسيجراف_افتراضي_جراف` | `pyoxigraph.DefaultGraph` | دالة |
| `بيوكسيجراف_بلانك_نود` | `pyoxigraph.BlankNode` | دالة |
| `بيوكسيجراف_بيوكسيجراف_بارس` | `pyoxigraph.pyoxigraph.parse` | دالة |
| `بيوكسيجراف_بيوكسيجراف_بارس_كويري_ريسولتس` | `pyoxigraph.pyoxigraph.parse_query_results` | دالة |
| `بيوكسيجراف_بيوكسيجراف_سيرياليز` | `pyoxigraph.pyoxigraph.serialize` | دالة |
| `بيوكسيجراف_تريبل` | `pyoxigraph.Triple` | دالة |
| `بيوكسيجراف_داتاسيت` | `pyoxigraph.Dataset` | دالة |
| `بيوكسيجراف_داتاسيت_أضف` | `pyoxigraph.Dataset.add` | دالة |
| `بيوكسيجراف_داتاسيت_احذف` | `pyoxigraph.Dataset.remove` | دالة |
| `بيوكسيجراف_داتاسيت_امسح` | `pyoxigraph.Dataset.clear` | دالة |
| `بيوكسيجراف_داتاسيت_تجاهل` | `pyoxigraph.Dataset.discard` | دالة |
| `بيوكسيجراف_داتاسيت_كانونيكاليز` | `pyoxigraph.Dataset.canonicalize` | دالة |
| `بيوكسيجراف_داتاسيت_كوادس_فور_جراف_اسم` | `pyoxigraph.Dataset.quads_for_graph_name` | دالة |
| `بيوكسيجراف_داتاسيت_كوادس_فور_سوبجيكت` | `pyoxigraph.Dataset.quads_for_subject` | دالة |
| `بيوكسيجراف_داتاسيت_كوادس_فور_محمول` | `pyoxigraph.Dataset.quads_for_predicate` | دالة |
| `بيوكسيجراف_داتاسيت_كوادس_فور_وبجيكت` | `pyoxigraph.Dataset.quads_for_object` | دالة |
| `بيوكسيجراف_ردف_فورمات` | `pyoxigraph.RdfFormat` | دالة |
| `بيوكسيجراف_ردف_فورمات_فروم_ميديا_نوع` | `pyoxigraph.RdfFormat.from_media_type` | دالة |
| `بيوكسيجراف_ردف_فورمات_فروم_يكستينسيون` | `pyoxigraph.RdfFormat.from_extension` | دالة |
| `بيوكسيجراف_ستور` | `pyoxigraph.Store` | دالة |
| `بيوكسيجراف_ستور_أضف` | `pyoxigraph.Store.add` | دالة |
| `بيوكسيجراف_ستور_أضف_جراف` | `pyoxigraph.Store.add_graph` | دالة |
| `بيوكسيجراف_ستور_احذف` | `pyoxigraph.Store.remove` | دالة |
| `بيوكسيجراف_ستور_احذف_جراف` | `pyoxigraph.Store.remove_graph` | دالة |
| `بيوكسيجراف_ستور_اقرأ_فقط` | `pyoxigraph.Store.read_only` | دالة |
| `بيوكسيجراف_ستور_امسح` | `pyoxigraph.Store.clear` | دالة |
| `بيوكسيجراف_ستور_امسح_جراف` | `pyoxigraph.Store.clear_graph` | دالة |
| `بيوكسيجراف_ستور_باكوب` | `pyoxigraph.Store.backup` | دالة |
| `بيوكسيجراف_ستور_بولك_حمّل` | `pyoxigraph.Store.bulk_load` | دالة |
| `بيوكسيجراف_ستور_بولك_مدّد` | `pyoxigraph.Store.bulk_extend` | دالة |
| `بيوكسيجراف_ستور_حدّث` | `pyoxigraph.Store.update` | دالة |
| `بيوكسيجراف_ستور_حمّل` | `pyoxigraph.Store.load` | دالة |
| `بيوكسيجراف_ستور_فرّغ` | `pyoxigraph.Store.dump` | دالة |
| `بيوكسيجراف_ستور_فلوش` | `pyoxigraph.Store.flush` | دالة |
| `بيوكسيجراف_ستور_كوادس_فور_باتيرن` | `pyoxigraph.Store.quads_for_pattern` | دالة |
| `بيوكسيجراف_ستور_كويري` | `pyoxigraph.Store.query` | دالة |
| `بيوكسيجراف_ستور_مدّد` | `pyoxigraph.Store.extend` | دالة |
| `بيوكسيجراف_ستور_ناميد_جرافس` | `pyoxigraph.Store.named_graphs` | دالة |
| `بيوكسيجراف_ستور_وبتيميز` | `pyoxigraph.Store.optimize` | دالة |
| `بيوكسيجراف_ستور_يحتوي_ناميد_جراف` | `pyoxigraph.Store.contains_named_graph` | دالة |
| `بيوكسيجراف_فاريابل` | `pyoxigraph.Variable` | دالة |
| `بيوكسيجراف_كانونيكاليزاتيون_الجوريثم` | `pyoxigraph.CanonicalizationAlgorithm` | دالة |
| `بيوكسيجراف_كواد` | `pyoxigraph.Quad` | دالة |
| `بيوكسيجراف_كواد_بارسير` | `pyoxigraph.QuadParser` | دالة |
| `بيوكسيجراف_كويري_بولين` | `pyoxigraph.QueryBoolean` | دالة |
| `بيوكسيجراف_كويري_بولين_سيرياليز` | `pyoxigraph.QueryBoolean.serialize` | دالة |
| `بيوكسيجراف_كويري_تريبليس` | `pyoxigraph.QueryTriples` | دالة |
| `بيوكسيجراف_كويري_تريبليس_سيرياليز` | `pyoxigraph.QueryTriples.serialize` | دالة |
| `بيوكسيجراف_كويري_ريسولتس_فورمات` | `pyoxigraph.QueryResultsFormat` | دالة |
| `بيوكسيجراف_كويري_ريسولتس_فورمات_فروم_ميديا_نوع` | `pyoxigraph.QueryResultsFormat.from_media_type` | دالة |
| `بيوكسيجراف_كويري_ريسولتس_فورمات_فروم_يكستينسيون` | `pyoxigraph.QueryResultsFormat.from_extension` | دالة |
| `بيوكسيجراف_كويري_سولوتيون` | `pyoxigraph.QuerySolution` | دالة |
| `بيوكسيجراف_كويري_سولوتيونس` | `pyoxigraph.QuerySolutions` | دالة |
| `بيوكسيجراف_كويري_سولوتيونس_سيرياليز` | `pyoxigraph.QuerySolutions.serialize` | دالة |
| `بيوكسيجراف_ليتيرال` | `pyoxigraph.Literal` | دالة |
| `بيوكسيجراف_ناميد_نود` | `pyoxigraph.NamedNode` | دالة |
