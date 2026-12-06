"""مولّد تلقائياً — مكتبة wrapt لـ APL.

مكتبة wrapt — المغلفات والديكورات للغة APL.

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
    "رابت_ديكوراتورس_ادابتير_غلاف": "wrapt.decorators.AdapterWrapper",
    "رابت_ديكوراتورس_ادابتير_فاكتوري": "wrapt.decorators.AdapterFactory",
    "رابت_ديكوراتورس_ديليجاتيد_ادابتير_فاكتوري": "wrapt.decorators.DelegatedAdapterFactory",
    "رابت_ديكوراتورس_سينتشرونيزيد": "wrapt.decorators.synchronized",
    "رابت_ديكوراتورس_مزخرف": "wrapt.decorators.decorator",
    "رابت_ورابيرس_ويث_ميتاكلاس": "wrapt.wrappers.with_metaclass",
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
    "رابت_باتشيس_PY2": "wrapt.patches.PY2",
    "رابت_ديكوراتورس_PY2": "wrapt.decorators.PY2",
    "رابت_ورابيرس_PY2": "wrapt.wrappers.PY2",
    "رابت_يمبورتير_PY2": "wrapt.importer.PY2",
}

IMPORT_MODULES = ['wrapt', 'wrapt.arguments', 'wrapt.decorators', 'wrapt.importer', 'wrapt.patches', 'wrapt.weakrefs', 'wrapt.wrappers']
IMPORT_CHECK = r"(?<![\w.])(?:wrapt)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

WRAPT_HELP = [
    "# wrapt - مكتبة wrapt — المغلفات والديكورات للغة APL",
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
