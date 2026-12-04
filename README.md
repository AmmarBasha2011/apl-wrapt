# مكتبة wrapt للغة APL

المغلفات والديكورات. كلمات عربية للغة APL تلف حزمة Python الحقيقية `wrapt`.

## التثبيت

```
عمار مكتبة تحميل wrapt
```

أو من داخل مشروعك:

```apl
استورد wrapt
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `wrapt`، فلازم تكون متسطبة:

```
pip install wrapt
```

## الكلمات اللي بتضيفها

**25 عنصراً عربياً** (الدوال: 25، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `رابت_ارجومينتس_فورماتارجسبيك` | `wrapt.arguments.formatargspec` | دالة |
| `رابت_باتشيس_ابلي_باتش` | `wrapt.patches.apply_patch` | دالة |
| `رابت_باتشيس_اتريبوت_غلاف` | `wrapt.patches.AttributeWrapper` | دالة |
| `رابت_باتشيس_باتش_فونكتيون_غلاف` | `wrapt.patches.patch_function_wrapper` | دالة |
| `رابت_باتشيس_ترانسينت_فونكتيون_غلاف` | `wrapt.patches.transient_function_wrapper` | دالة |
| `رابت_باتشيس_ريسولف_مسار` | `wrapt.patches.resolve_path` | دالة |
| `رابت_باتشيس_فونكتيون_غلاف` | `wrapt.patches.function_wrapper` | دالة |
| `رابت_باتشيس_وراب_فونكتيون_غلاف` | `wrapt.patches.wrap_function_wrapper` | دالة |
| `رابت_باتشيس_وراب_وبجيكت` | `wrapt.patches.wrap_object` | دالة |
| `رابت_باتشيس_وراب_وبجيكت_اتريبوت` | `wrapt.patches.wrap_object_attribute` | دالة |
| `رابت_ديكوراتورس_ادابتير_فاكتوري` | `wrapt.decorators.AdapterFactory` | دالة |
| `رابت_ديكوراتورس_مزخرف` | `wrapt.decorators.decorator` | دالة |
| `رابت_ورابيرس_بارتيال_كالابل_وبجيكت_بروكسي` | `wrapt.wrappers.PartialCallableObjectProxy` | دالة |
| `رابت_ورابيرس_باوند_فونكتيون_غلاف` | `wrapt.wrappers.BoundFunctionWrapper` | دالة |
| `رابت_ورابيرس_فونكتيون_غلاف` | `wrapt.wrappers.FunctionWrapper` | دالة |
| `رابت_ورابيرس_كالابل_وبجيكت_بروكسي` | `wrapt.wrappers.CallableObjectProxy` | دالة |
| `رابت_ورابيرس_وبجيكت_بروكسي` | `wrapt.wrappers.ObjectProxy` | دالة |
| `رابت_ويكريفس_ضعيف_فونكتيون_بروكسي` | `wrapt.weakrefs.WeakFunctionProxy` | دالة |
| `رابت_يمبورتير_ديسكوفير_بوست_يمبورت_هوكس` | `wrapt.importer.discover_post_import_hooks` | دالة |
| `رابت_يمبورتير_ريجيستير_بوست_يمبورت_هوك` | `wrapt.importer.register_post_import_hook` | دالة |
| `رابت_يمبورتير_نوتيفي_مودول_لوديد` | `wrapt.importer.notify_module_loaded` | دالة |
| `رابت_يمبورتير_وهين_يمبورتيد` | `wrapt.importer.when_imported` | دالة |
| `رابت_يمبورتير_يمبورت_هوك_فيندير` | `wrapt.importer.ImportHookFinder` | دالة |
| `رابت_يمبورتير_يمبورت_هوك_فيندير_جد_سبيك` | `wrapt.importer.ImportHookFinder.find_spec` | دالة |
| `رابت_يمبورتير_يمبورت_هوك_فيندير_جد_مودول` | `wrapt.importer.ImportHookFinder.find_module` | دالة |
