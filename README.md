# مكتبة utils للغة APL

مكتبة utils للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `utils`.

## التثبيت

```
عمار مكتبة تحميل utils
```

أو من داخل مشروعك:

```apl
استورد utils
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `utils`، فلازم تكون متسطبة:

```
pip install utils
```

## الكلمات اللي بتضيفها

**32 عنصراً عربياً** (الدوال: 32، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `وتيلس_بولس_كسور` | `utils.bools.xor` | دالة |
| `وتيلس_داتيس_أيام_اجو` | `utils.dates.days_ago` | دالة |
| `وتيلس_داتيس_أيام_اهيد` | `utils.dates.days_ahead` | دالة |
| `وتيلس_داتيس_إلى_تاريخ_ووقت` | `utils.dates.to_datetime` | دالة |
| `وتيلس_داتيس_تاريخ_فروم_نص` | `utils.dates.date_from_string` | دالة |
| `وتيلس_داتيس_ديسكونتينواوس_وقت_بيريود` | `utils.dates.DiscontinuousTimePeriod` | دالة |
| `وتيلس_داتيس_وقت_بيريود` | `utils.dates.TimePeriod` | دالة |
| `وتيلس_داتيس_وقت_بيريود_جلب_كونتينينج_بيريود` | `utils.dates.TimePeriod.get_containing_period` | دالة |
| `وتيلس_داتيس_وقت_بيريود_وفيرلابس` | `utils.dates.TimePeriod.overlaps` | دالة |
| `وتيلس_داتيس_وقت_بيريود_يحتوي` | `utils.dates.TimePeriod.contains` | دالة |
| `وتيلس_ديكتس_تشينيد_قاموس_تشينيد_قاموس` | `utils.dicts.chained_dict.ChainedDict` | دالة |
| `وتيلس_ديكتس_تشينيد_قاموس_تشينيد_قاموس_عناصر` | `utils.dicts.chained_dict.ChainedDict.items` | دالة |
| `وتيلس_ديكتس_تشينيد_قاموس_تشينيد_قاموس_مفاتيح` | `utils.dicts.chained_dict.ChainedDict.keys` | دالة |
| `وتيلس_ديكتس_تشينيد_قاموس_تشينيد_قاموس_يتيركيس` | `utils.dicts.chained_dict.ChainedDict.iterkeys` | دالة |
| `وتيلس_ديكتس_تشينيد_قاموس_تشينيد_قاموس_يتيريتيمس` | `utils.dicts.chained_dict.ChainedDict.iteritems` | دالة |
| `وتيلس_ديكتس_ليميتيد_قاموس_ليميتيد_قاموس` | `utils.dicts.limited_dict.LimitedDict` | دالة |
| `وتيلس_ديكتس_هيلبيرس_تقاطع` | `utils.dicts.helpers.intersection` | دالة |
| `وتيلس_ديكتس_هيلبيرس_سوبتراكت` | `utils.dicts.helpers.subtract` | دالة |
| `وتيلس_ديكتس_هيلبيرس_سوبتراكت_حسب_مفتاح` | `utils.dicts.helpers.subtract_by_key` | دالة |
| `وتيلس_ديكتس_هيلبيرس_سيتديفاولتس` | `utils.dicts.helpers.setdefaults` | دالة |
| `وتيلس_ديكتس_هيلبيرس_فروم_كيد_يتيرابل` | `utils.dicts.helpers.from_keyed_iterable` | دالة |
| `وتيلس_ديكتس_هيلبيرس_وينو_حسب_مفاتيح` | `utils.dicts.helpers.winnow_by_keys` | دالة |
| `وتيلس_ديكتس_هيلبيرس_وينويد_نتيجة` | `utils.dicts.helpers.WinnowedResult` | دالة |
| `وتيلس_ليستس_سطّح` | `utils.lists.flatten` | دالة |
| `وتيلس_ليستس_فلات_طبّق` | `utils.lists.flat_map` | دالة |
| `وتيلس_ليستس_ونليست` | `utils.lists.unlist` | دالة |
| `وتيلس_ماث_ضرب` | `utils.math.product` | دالة |
| `وتيلس_وبجيكتس_جلب_اتر` | `utils.objects.get_attr` | دالة |
| `وتيلس_وبجيكتس_يموتابل` | `utils.objects.immutable` | دالة |
| `وتيلس_وبجيكتس_يموتابل_غلاف` | `utils.objects.ImmutableWrapper` | دالة |
| `وتيلس_ينوم_ينوم` | `utils.enum.Enum` | دالة |
| `وتيلس_ينوم_ينوم_عنصر` | `utils.enum.EnumItem` | دالة |
