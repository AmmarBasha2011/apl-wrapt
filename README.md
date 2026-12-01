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

**56 عنصراً عربياً** (الدوال: 50، الثوابت: 6).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `رابت_ارجومينتس_فورماتارجسبيك` | `wrapt.arguments.formatargspec` | دالة |
| `رابت_باتشيس_ابلي_باتش` | `wrapt.patches.apply_patch` | دالة |
| `رابت_باتشيس_اتريبوت_غلاف` | `wrapt.patches.AttributeWrapper` | دالة |
| `رابت_باتشيس_باتش_فونكتيون_غلاف` | `wrapt.patches.patch_function_wrapper` | دالة |
| `رابت_باتشيس_ترانسينت_فونكتيون_غلاف` | `wrapt.patches.transient_function_wrapper` | دالة |
| `رابت_باتشيس_جد_غلاف` | `wrapt.patches.find_wrapper` | دالة |
| `رابت_باتشيس_ريسولف_مسار` | `wrapt.patches.resolve_path` | دالة |
| `رابت_باتشيس_ريسولف_ونير` | `wrapt.patches.resolve_owner` | دالة |
| `رابت_باتشيس_سكوبيد_فونكتيون_غلاف` | `wrapt.patches.scoped_function_wrapper` | دالة |
| `رابت_باتشيس_غلاف_سلسلة` | `wrapt.patches.wrapper_chain` | دالة |
| `رابت_باتشيس_فونكتيون_غلاف` | `wrapt.patches.function_wrapper` | دالة |
| `رابت_باتشيس_هل_ورابيد_حسب` | `wrapt.patches.is_wrapped_by` | دالة |
| `رابت_باتشيس_وراب_فونكتيون_غلاف` | `wrapt.patches.wrap_function_wrapper` | دالة |
| `رابت_باتشيس_وراب_وبجيكت` | `wrapt.patches.wrap_object` | دالة |
| `رابت_باتشيس_وراب_وبجيكت_اتريبوت` | `wrapt.patches.wrap_object_attribute` | دالة |
| `رابت_باتشيس_ونوراب_وبجيكت` | `wrapt.patches.unwrap_object` | دالة |
| `رابت_باتشيس_ونورابيد` | `wrapt.patches.unwrapped` | دالة |
| `رابت_بروكسيس_اوتو_وبجيكت_بروكسي` | `wrapt.proxies.AutoObjectProxy` | دالة |
| `رابت_بروكسيس_كسول_وبجيكت_بروكسي` | `wrapt.proxies.LazyObjectProxy` | دالة |
| `رابت_بروكسيس_كسول_يمبورت` | `wrapt.proxies.lazy_import` | دالة |
| `رابت_بروكسيس_وبجيكت_بروكسي` | `wrapt.proxies.ObjectProxy` | دالة |
| `رابت_دوك_ويث_دوك` | `wrapt.doc.with_doc` | دالة |
| `رابت_ديكوراتورس_ادابتير_فاكتوري` | `wrapt.decorators.AdapterFactory` | دالة |
| `رابت_ديكوراتورس_مزخرف` | `wrapt.decorators.decorator` | دالة |
| `رابت_سيجناتور_ويث_سيجناتور` | `wrapt.signature.with_signature` | دالة |
| `رابت_سينتشرونيزاتيون_اسينك_إلى_تزامن` | `wrapt.synchronization.async_to_sync` | دالة |
| `رابت_سينتشرونيزاتيون_تزامن_إلى_اسينك` | `wrapt.synchronization.sync_to_async` | دالة |
| `رابت_سينتشرونيزاتيون_سينتشرونيزيد` | `wrapt.synchronization.synchronized` | دالة |
| `رابت_سينتشرونيزاتيون_مارك_اس_اسينك` | `wrapt.synchronization.mark_as_async` | دالة |
| `رابت_سينتشرونيزاتيون_مارك_اس_تزامن` | `wrapt.synchronization.mark_as_sync` | دالة |
| `رابت_كاتشينج_الأقل_حديثاً_ذاكرة_مؤقتة` | `wrapt.caching.lru_cache` | دالة |
| `رابت_ورابيرس_بارتيال_كالابل_وبجيكت_بروكسي` | `wrapt.wrappers.PartialCallableObjectProxy` | دالة |
| `رابت_ورابيرس_باوند_فونكتيون_غلاف` | `wrapt.wrappers.BoundFunctionWrapper` | دالة |
| `رابت_ورابيرس_فونكتيون_غلاف` | `wrapt.wrappers.FunctionWrapper` | دالة |
| `رابت_ورابيرس_كالابل_وبجيكت_بروكسي` | `wrapt.wrappers.CallableObjectProxy` | دالة |
| `رابت_ورابيرس_وبجيكت_بروكسي` | `wrapt.wrappers.ObjectProxy` | دالة |
| `رابت_ويكريفس_ضعيف_فونكتيون_بروكسي` | `wrapt.weakrefs.WeakFunctionProxy` | دالة |
| `رابت_يكسيبتيونس_تارجيت_مودول_نوت_فاوند_خطأ` | `wrapt.exceptions.TargetModuleNotFoundError` | دالة |
| `رابت_يكسيبتيونس_غلاف_سلسلة_تو_ديب_خطأ` | `wrapt.exceptions.WrapperChainTooDeepError` | دالة |
| `رابت_يكسيبتيونس_غلاف_نوت_اوتيرموست_خطأ` | `wrapt.exceptions.WrapperNotOutermostError` | دالة |
| `رابت_يكسيبتيونس_غلاف_نوت_فاوند_خطأ` | `wrapt.exceptions.WrapperNotFoundError` | دالة |
| `رابت_يكسيبتيونس_غلاف_نوت_ينيتياليزيد_خطأ` | `wrapt.exceptions.WrapperNotInitializedError` | دالة |
| `رابت_يكسيبتيونس_مسار_ريسولوتيون_خطأ` | `wrapt.exceptions.PathResolutionError` | دالة |
| `رابت_يمبورتير_ديسكوفير_بوست_يمبورت_هوكس` | `wrapt.importer.discover_post_import_hooks` | دالة |
| `رابت_يمبورتير_ريجيستير_بوست_يمبورت_هوك` | `wrapt.importer.register_post_import_hook` | دالة |
| `رابت_يمبورتير_نوتيفي_مودول_لوديد` | `wrapt.importer.notify_module_loaded` | دالة |
| `رابت_يمبورتير_وهين_يمبورتيد` | `wrapt.importer.when_imported` | دالة |
| `رابت_يمبورتير_يمبورت_هوك_فيندير` | `wrapt.importer.ImportHookFinder` | دالة |
| `رابت_يمبورتير_يمبورت_هوك_فيندير_جد_سبيك` | `wrapt.importer.ImportHookFinder.find_spec` | دالة |
| `رابت_يمبورتير_يمبورت_هوك_فيندير_جد_مودول` | `wrapt.importer.ImportHookFinder.find_module` | دالة |
| `رابت_سيجناتور_CO_فارارجس` | `wrapt.signature.CO_VARARGS` | ثابت |
| `رابت_سيجناتور_CO_فاركيوردس` | `wrapt.signature.CO_VARKEYWORDS` | ثابت |
| `رابت_سينتشرونيزاتيون_CO_ASYNC_جينيراتور` | `wrapt.synchronization.CO_ASYNC_GENERATOR` | ثابت |
| `رابت_سينتشرونيزاتيون_CO_جينيراتور` | `wrapt.synchronization.CO_GENERATOR` | ثابت |
| `رابت_سينتشرونيزاتيون_CO_كوراوتين` | `wrapt.synchronization.CO_COROUTINE` | ثابت |
| `رابت_سينتشرونيزاتيون_CO_يتيرابل_كوراوتين` | `wrapt.synchronization.CO_ITERABLE_COROUTINE` | ثابت |
