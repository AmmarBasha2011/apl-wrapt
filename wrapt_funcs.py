"""مولّد تلقائياً — مكتبة wrapt لـ APL.

المغلفات والديكورات.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية wrapt، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

WRAPT_FUNCS = {
    "رابت_ارجومينتس_فورماتارجسبيك": "wrapt.arguments.formatargspec",
    "رابت_باتشيس_ابلي_باتش": "wrapt.patches.apply_patch",
    "رابت_باتشيس_اتريبوت_غلاف": "wrapt.patches.AttributeWrapper",
    "رابت_باتشيس_باتش_فونكتيون_غلاف": "wrapt.patches.patch_function_wrapper",
    "رابت_باتشيس_ترانسينت_فونكتيون_غلاف": "wrapt.patches.transient_function_wrapper",
    "رابت_باتشيس_جد_غلاف": "wrapt.patches.find_wrapper",
    "رابت_باتشيس_ريسولف_مسار": "wrapt.patches.resolve_path",
    "رابت_باتشيس_ريسولف_ونير": "wrapt.patches.resolve_owner",
    "رابت_باتشيس_سكوبيد_فونكتيون_غلاف": "wrapt.patches.scoped_function_wrapper",
    "رابت_باتشيس_غلاف_سلسلة": "wrapt.patches.wrapper_chain",
    "رابت_باتشيس_فونكتيون_غلاف": "wrapt.patches.function_wrapper",
    "رابت_باتشيس_هل_ورابيد_حسب": "wrapt.patches.is_wrapped_by",
    "رابت_باتشيس_وراب_فونكتيون_غلاف": "wrapt.patches.wrap_function_wrapper",
    "رابت_باتشيس_وراب_وبجيكت": "wrapt.patches.wrap_object",
    "رابت_باتشيس_وراب_وبجيكت_اتريبوت": "wrapt.patches.wrap_object_attribute",
    "رابت_باتشيس_ونوراب_وبجيكت": "wrapt.patches.unwrap_object",
    "رابت_باتشيس_ونورابيد": "wrapt.patches.unwrapped",
    "رابت_بروكسيس_اوتو_وبجيكت_بروكسي": "wrapt.proxies.AutoObjectProxy",
    "رابت_بروكسيس_كسول_وبجيكت_بروكسي": "wrapt.proxies.LazyObjectProxy",
    "رابت_بروكسيس_كسول_يمبورت": "wrapt.proxies.lazy_import",
    "رابت_بروكسيس_وبجيكت_بروكسي": "wrapt.proxies.ObjectProxy",
    "رابت_دوك_ويث_دوك": "wrapt.doc.with_doc",
    "رابت_ديكوراتورس_ادابتير_فاكتوري": "wrapt.decorators.AdapterFactory",
    "رابت_ديكوراتورس_مزخرف": "wrapt.decorators.decorator",
    "رابت_سيجناتور_ويث_سيجناتور": "wrapt.signature.with_signature",
    "رابت_سينتشرونيزاتيون_اسينك_إلى_تزامن": "wrapt.synchronization.async_to_sync",
    "رابت_سينتشرونيزاتيون_تزامن_إلى_اسينك": "wrapt.synchronization.sync_to_async",
    "رابت_سينتشرونيزاتيون_سينتشرونيزيد": "wrapt.synchronization.synchronized",
    "رابت_سينتشرونيزاتيون_مارك_اس_اسينك": "wrapt.synchronization.mark_as_async",
    "رابت_سينتشرونيزاتيون_مارك_اس_تزامن": "wrapt.synchronization.mark_as_sync",
    "رابت_كاتشينج_الأقل_حديثاً_ذاكرة_مؤقتة": "wrapt.caching.lru_cache",
    "رابت_ورابيرس_بارتيال_كالابل_وبجيكت_بروكسي": "wrapt.wrappers.PartialCallableObjectProxy",
    "رابت_ورابيرس_باوند_فونكتيون_غلاف": "wrapt.wrappers.BoundFunctionWrapper",
    "رابت_ورابيرس_فونكتيون_غلاف": "wrapt.wrappers.FunctionWrapper",
    "رابت_ورابيرس_كالابل_وبجيكت_بروكسي": "wrapt.wrappers.CallableObjectProxy",
    "رابت_ورابيرس_وبجيكت_بروكسي": "wrapt.wrappers.ObjectProxy",
    "رابت_ويكريفس_ضعيف_فونكتيون_بروكسي": "wrapt.weakrefs.WeakFunctionProxy",
    "رابت_يكسيبتيونس_تارجيت_مودول_نوت_فاوند_خطأ": "wrapt.exceptions.TargetModuleNotFoundError",
    "رابت_يكسيبتيونس_غلاف_سلسلة_تو_ديب_خطأ": "wrapt.exceptions.WrapperChainTooDeepError",
    "رابت_يكسيبتيونس_غلاف_نوت_اوتيرموست_خطأ": "wrapt.exceptions.WrapperNotOutermostError",
    "رابت_يكسيبتيونس_غلاف_نوت_فاوند_خطأ": "wrapt.exceptions.WrapperNotFoundError",
    "رابت_يكسيبتيونس_غلاف_نوت_ينيتياليزيد_خطأ": "wrapt.exceptions.WrapperNotInitializedError",
    "رابت_يكسيبتيونس_مسار_ريسولوتيون_خطأ": "wrapt.exceptions.PathResolutionError",
    "رابت_يمبورتير_ديسكوفير_بوست_يمبورت_هوكس": "wrapt.importer.discover_post_import_hooks",
    "رابت_يمبورتير_ريجيستير_بوست_يمبورت_هوك": "wrapt.importer.register_post_import_hook",
    "رابت_يمبورتير_نوتيفي_مودول_لوديد": "wrapt.importer.notify_module_loaded",
    "رابت_يمبورتير_وهين_يمبورتيد": "wrapt.importer.when_imported",
    "رابت_يمبورتير_يمبورت_هوك_فيندير": "wrapt.importer.ImportHookFinder",
    "رابت_يمبورتير_يمبورت_هوك_فيندير_جد_سبيك": "wrapt.importer.ImportHookFinder.find_spec",
    "رابت_يمبورتير_يمبورت_هوك_فيندير_جد_مودول": "wrapt.importer.ImportHookFinder.find_module",
}

WRAPT_CONSTS = {
    "رابت_سيجناتور_CO_فارارجس": "wrapt.signature.CO_VARARGS",
    "رابت_سيجناتور_CO_فاركيوردس": "wrapt.signature.CO_VARKEYWORDS",
    "رابت_سينتشرونيزاتيون_CO_ASYNC_جينيراتور": "wrapt.synchronization.CO_ASYNC_GENERATOR",
    "رابت_سينتشرونيزاتيون_CO_جينيراتور": "wrapt.synchronization.CO_GENERATOR",
    "رابت_سينتشرونيزاتيون_CO_كوراوتين": "wrapt.synchronization.CO_COROUTINE",
    "رابت_سينتشرونيزاتيون_CO_يتيرابل_كوراوتين": "wrapt.synchronization.CO_ITERABLE_COROUTINE",
}

IMPORT_MODULES = ['wrapt', 'wrapt.arguments', 'wrapt.caching', 'wrapt.decorators', 'wrapt.doc', 'wrapt.exceptions', 'wrapt.importer', 'wrapt.patches', 'wrapt.proxies', 'wrapt.signature', 'wrapt.synchronization', 'wrapt.weakrefs', 'wrapt.wrappers']
IMPORT_CHECK = r"(?<![\w.])(?:wrapt)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

WRAPT_HELP = [
    "# wrapt - المغلفات والديكورات",
]

_WRAPT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _wrapt_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in WRAPT_CONSTS:
        return WRAPT_CONSTS[word]
    if word in WRAPT_FUNCS:
        return WRAPT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def WRAPT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _WRAPT_TOKEN.sub(_wrapt_replace, text)
