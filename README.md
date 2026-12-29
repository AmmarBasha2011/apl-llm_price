Last updated: 2026-12-08

# مكتبة llm_price للغة APL

مكتبة llm_price للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `llm_price`.

## التثبيت

```
عمار مكتبة تحميل llm_price
```

أو من داخل مشروعك:

```apl
استورد llm_price
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `llm_price`، فلازم تكون متسطبة:

```
pip install llm-price
```

## الكلمات اللي بتضيفها

**18 عنصراً عربياً** (الدوال: 18، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `لم_بريك_أنواع_توكين_بريك` | `llm_price.types.TokenPrice` | دالة |
| `لم_بريك_أنواع_توكين_وساج` | `llm_price.types.TokenUsage` | دالة |
| `لم_بريك_أنواع_موني` | `llm_price.types.Money` | دالة |
| `لم_بريك_بريسينج_كوست_بريكدون` | `llm_price.pricing.CostBreakdown` | دالة |
| `لم_بريك_بريسينج_كوست_فروم_توكينس` | `llm_price.pricing.cost_from_tokens` | دالة |
| `لم_بريك_بريسينج_كوست_فروم_نص` | `llm_price.pricing.cost_from_text` | دالة |
| `لم_بريك_بريسينج_مجموع_كوست` | `llm_price.pricing.sum_cost` | دالة |
| `لم_بريك_بيانات_جلب_موديل_معلومات` | `llm_price.data.get_model_info` | دالة |
| `لم_بريك_بيانات_قائمة_موديلس` | `llm_price.data.list_models` | دالة |
| `لم_بريك_بيانات_موديل_معلومات` | `llm_price.data.ModelInfo` | دالة |
| `لم_بريك_توكينس_يستيمات_توكينس` | `llm_price.tokens.estimate_tokens` | دالة |
| `لم_بريك_كلي_كوست` | `llm_price.cli.cost` | دالة |
| `لم_بريك_كلي_مجموع` | `llm_price.cli.sum` | دالة |
| `لم_بريك_كلي_موديلس` | `llm_price.cli.models` | دالة |
| `لم_بريك_كورينسي_جلب_فكس_معدل` | `llm_price.currency.get_fx_rate` | دالة |
| `لم_بريك_كورينسي_جلب_فكس_وسد_إلى_ينر` | `llm_price.currency.get_fx_usd_to_inr` | دالة |
| `لم_بريك_كورينسي_فكس_معدل_ذاكرة_مؤقتة` | `llm_price.currency.FxRateCache` | دالة |
| `لم_بريك_كورينسي_كونفيرت_موني` | `llm_price.currency.convert_money` | دالة |
