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
    "رابت_باتشيس_ريسولف_مسار": "wrapt.patches.resolve_path",
    "رابت_باتشيس_فونكتيون_غلاف": "wrapt.patches.function_wrapper",
    "رابت_باتشيس_وراب_فونكتيون_غلاف": "wrapt.patches.wrap_function_wrapper",
    "رابت_باتشيس_وراب_وبجيكت": "wrapt.patches.wrap_object",
    "رابت_باتشيس_وراب_وبجيكت_اتريبوت": "wrapt.patches.wrap_object_attribute",
    "رابت_ديكوراتورس_ادابتير_فاكتوري": "wrapt.decorators.AdapterFactory",
    "رابت_ديكوراتورس_مزخرف": "wrapt.decorators.decorator",
    "رابت_ورابيرس_بارتيال_كالابل_وبجيكت_بروكسي": "wrapt.wrappers.PartialCallableObjectProxy",
    "رابت_ورابيرس_باوند_فونكتيون_غلاف": "wrapt.wrappers.BoundFunctionWrapper",
    "رابت_ورابيرس_فونكتيون_غلاف": "wrapt.wrappers.FunctionWrapper",
    "رابت_ورابيرس_كالابل_وبجيكت_بروكسي": "wrapt.wrappers.CallableObjectProxy",
    "رابت_ورابيرس_وبجيكت_بروكسي": "wrapt.wrappers.ObjectProxy",
    "رابت_ويكريفس_ضعيف_فونكتيون_بروكسي": "wrapt.weakrefs.WeakFunctionProxy",
    "رابت_يمبورتير_ديسكوفير_بوست_يمبورت_هوكس": "wrapt.importer.discover_post_import_hooks",
    "رابت_يمبورتير_ريجيستير_بوست_يمبورت_هوك": "wrapt.importer.register_post_import_hook",
    "رابت_يمبورتير_نوتيفي_مودول_لوديد": "wrapt.importer.notify_module_loaded",
    "رابت_يمبورتير_وهين_يمبورتيد": "wrapt.importer.when_imported",
    "رابت_يمبورتير_يمبورت_هوك_فيندير": "wrapt.importer.ImportHookFinder",
    "رابت_يمبورتير_يمبورت_هوك_فيندير_جد_سبيك": "wrapt.importer.ImportHookFinder.find_spec",
    "رابت_يمبورتير_يمبورت_هوك_فيندير_جد_مودول": "wrapt.importer.ImportHookFinder.find_module",
}

WRAPT_CONSTS = {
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
