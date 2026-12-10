"""مولّد تلقائياً — مكتبة jsonschema_path لـ APL.

مكتبة jsonschema_path للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية jsonschema_path، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

JSONSCHEMA_PATH_FUNCS = {
    "جسونستشيما_مسار_اكسيسورس_ستشيما_اكسيسور": "jsonschema_path.accessors.SchemaAccessor",
    "جسونستشيما_مسار_اكسيسورس_ستشيما_اكسيسور_اقرأ": "jsonschema_path.accessors.SchemaAccessor.read",
    "جسونستشيما_مسار_اكسيسورس_ستشيما_اكسيسور_جلب_ريسولفيد": "jsonschema_path.accessors.SchemaAccessor.get_resolved",
    "جسونستشيما_مسار_اكسيسورس_ستشيما_اكسيسور_حالة": "jsonschema_path.accessors.SchemaAccessor.stat",
    "جسونستشيما_مسار_اكسيسورس_ستشيما_اكسيسور_ريسولف": "jsonschema_path.accessors.SchemaAccessor.resolve",
    "جسونستشيما_مسار_اكسيسورس_ستشيما_اكسيسور_ريكوير_تشيلد": "jsonschema_path.accessors.SchemaAccessor.require_child",
    "جسونستشيما_مسار_اكسيسورس_ستشيما_اكسيسور_طول": "jsonschema_path.accessors.SchemaAccessor.len",
    "جسونستشيما_مسار_اكسيسورس_ستشيما_اكسيسور_فروم_ستشيما": "jsonschema_path.accessors.SchemaAccessor.from_schema",
    "جسونستشيما_مسار_اكسيسورس_ستشيما_اكسيسور_مفاتيح": "jsonschema_path.accessors.SchemaAccessor.keys",
    "جسونستشيما_مسار_اكسيسورس_ستشيما_اكسيسور_يحتوي": "jsonschema_path.accessors.SchemaAccessor.contains",
    "جسونستشيما_مسار_باثس_ستشيما_مسار": "jsonschema_path.paths.SchemaPath",
    "جسونستشيما_مسار_باثس_ستشيما_مسار_اس_وري": "jsonschema_path.paths.SchemaPath.as_uri",
    "جسونستشيما_مسار_باثس_ستشيما_مسار_افتح": "jsonschema_path.paths.SchemaPath.open",
    "جسونستشيما_مسار_باثس_ستشيما_مسار_اقرأ_منطقي": "jsonschema_path.paths.SchemaPath.read_bool",
    "جسونستشيما_مسار_باثس_ستشيما_مسار_اقرأ_نص": "jsonschema_path.paths.SchemaPath.read_str",
    "جسونستشيما_مسار_باثس_ستشيما_مسار_اقرأ_نص_ور_قائمة": "jsonschema_path.paths.SchemaPath.read_str_or_list",
    "جسونستشيما_مسار_باثس_ستشيما_مسار_ريسولف": "jsonschema_path.paths.SchemaPath.resolve",
    "جسونستشيما_مسار_باثس_ستشيما_مسار_فروم_قاموس": "jsonschema_path.paths.SchemaPath.from_dict",
    "جسونستشيما_مسار_باثس_ستشيما_مسار_فروم_مسار": "jsonschema_path.paths.SchemaPath.from_path",
    "جسونستشيما_مسار_باثس_ستشيما_مسار_فروم_ملف": "jsonschema_path.paths.SchemaPath.from_file",
    "جسونستشيما_مسار_باثس_ستشيما_مسار_فروم_ملف_مسار": "jsonschema_path.paths.SchemaPath.from_file_path",
    "جسونستشيما_مسار_باثس_ستشيما_مسار_نص_عناصر": "jsonschema_path.paths.SchemaPath.str_items",
    "جسونستشيما_مسار_باثس_ستشيما_مسار_نص_مفاتيح": "jsonschema_path.paths.SchemaPath.str_keys",
    "جسونستشيما_مسار_تيبينج_هل_نص_تسلسل": "jsonschema_path.typing.is_str_sequence",
    "جسونستشيما_مسار_ريتريفيرس_ستشيما_ريتريفير": "jsonschema_path.retrievers.SchemaRetriever",
    "جسونستشيما_مسار_ريديرس_أساس_ريدير": "jsonschema_path.readers.BaseReader",
    "جسونستشيما_مسار_ريديرس_أساس_ريدير_اقرأ": "jsonschema_path.readers.BaseReader.read",
    "جسونستشيما_مسار_ريديرس_مسار_ريدير": "jsonschema_path.readers.PathReader",
    "جسونستشيما_مسار_ريديرس_مسار_ريدير_اقرأ": "jsonschema_path.readers.PathReader.read",
    "جسونستشيما_مسار_ريديرس_ملف_ريدير": "jsonschema_path.readers.FileReader",
    "جسونستشيما_مسار_ريديرس_ملف_ريدير_اقرأ": "jsonschema_path.readers.FileReader.read",
    "جسونستشيما_مسار_ريديرس_ملف_مسار_ريدير": "jsonschema_path.readers.FilePathReader",
    "جسونستشيما_مسار_ريسولفيرس_ريسولف_نتيجة": "jsonschema_path.resolvers.ResolveResult",
    "جسونستشيما_مسار_ريسولفيرس_مخزّن_مسار_ريسولفير": "jsonschema_path.resolvers.CachedPathResolver",
    "جسونستشيما_مسار_ريسولفيرس_مخزّن_مسار_ريسولفير_ريسولف": "jsonschema_path.resolvers.CachedPathResolver.resolve",
    "جسونستشيما_مسار_كاتشيس_بريفيكس_ريسولفيد_ذاكرة_مؤقتة": "jsonschema_path.caches.PrefixResolvedCache",
    "جسونستشيما_مسار_كاتشيس_بريفيكس_ريسولفيد_ذاكرة_مؤقتة_الأطول_بريفيكس_هيت": "jsonschema_path.caches.PrefixResolvedCache.longest_prefix_hit",
    "جسونستشيما_مسار_كاتشيس_بريفيكس_ريسولفيد_ذاكرة_مؤقتة_ريبلاك": "jsonschema_path.caches.PrefixResolvedCache.replace",
    "جسونستشيما_مسار_كاتشيس_بريفيكس_ريسولفيد_ذاكرة_مؤقتة_ستور_ينتيرميديات": "jsonschema_path.caches.PrefixResolvedCache.store_intermediate",
    "جسونستشيما_مسار_كاتشيس_بريفيكس_ريسولفيد_ذاكرة_مؤقتة_سيد_روت": "jsonschema_path.caches.PrefixResolvedCache.seed_root",
    "جسونستشيما_مسار_كاتشيس_فول_مسار_ريسولفيد_ذاكرة_مؤقتة": "jsonschema_path.caches.FullPathResolvedCache",
    "جسونستشيما_مسار_كاتشيس_فول_مسار_ريسولفيد_ذاكرة_مؤقتة_جلب": "jsonschema_path.caches.FullPathResolvedCache.get",
    "جسونستشيما_مسار_كاتشيس_فول_مسار_ريسولفيد_ذاكرة_مؤقتة_ضبط": "jsonschema_path.caches.FullPathResolvedCache.set",
    "جسونستشيما_مسار_لوديرس_جسونستشيما_ساف_لودير": "jsonschema_path.loaders.JsonschemaSafeLoader",
    "جسونستشيما_مسار_لوديرس_ليميتيد_ساف_لودير": "jsonschema_path.loaders.LimitedSafeLoader",
    "جسونستشيما_مسار_نوديس_ستشيما_نود": "jsonschema_path.nodes.SchemaNode",
    "جسونستشيما_مسار_هاندليرس_بروتوكولس_سوبورتس_اقرأ": "jsonschema_path.handlers.protocols.SupportsRead",
    "جسونستشيما_مسار_هاندليرس_بروتوكولس_سوبورتس_اقرأ_اقرأ": "jsonschema_path.handlers.protocols.SupportsRead.read",
    "جسونستشيما_مسار_هاندليرس_ريكويستس_ورل_ريكويستس_هاندلير": "jsonschema_path.handlers.requests.UrlRequestsHandler",
    "جسونستشيما_مسار_هاندليرس_ملف_أساس_ملف_مسار_هاندلير": "jsonschema_path.handlers.file.BaseFilePathHandler",
    "جسونستشيما_مسار_هاندليرس_ملف_ملف_مسار_هاندلير": "jsonschema_path.handlers.file.FilePathHandler",
    "جسونستشيما_مسار_هاندليرس_ملف_ملف_هاندلير": "jsonschema_path.handlers.file.FileHandler",
    "جسونستشيما_مسار_هاندليرس_وتيلس_وري_إلى_مسار": "jsonschema_path.handlers.utils.uri_to_path",
    "جسونستشيما_مسار_هاندليرس_ورليب_ورليب_هاندلير": "jsonschema_path.handlers.urllib.UrllibHandler",
    "جسونستشيما_مسار_وتيلس_هل_ريف": "jsonschema_path.utils.is_ref",
}

JSONSCHEMA_PATH_CONSTS = {
    "جسونستشيما_مسار_باثس_SPEC_سيباراتور": "jsonschema_path.paths.SPEC_SEPARATOR",
    "جسونستشيما_مسار_ريتريفيرس_USE_ريكويستس": "jsonschema_path.retrievers.USE_REQUESTS",
    "جسونستشيما_مسار_لوديرس_TYPE_تشيكينج": "jsonschema_path.loaders.TYPE_CHECKING",
    "جسونستشيما_مسار_هاندليرس_TYPE_تشيكينج": "jsonschema_path.handlers.TYPE_CHECKING",
}

IMPORT_MODULES = ['jsonschema_path', 'jsonschema_path.accessors', 'jsonschema_path.caches', 'jsonschema_path.handlers', 'jsonschema_path.handlers.file', 'jsonschema_path.handlers.protocols', 'jsonschema_path.handlers.requests', 'jsonschema_path.handlers.urllib', 'jsonschema_path.handlers.utils', 'jsonschema_path.loaders', 'jsonschema_path.nodes', 'jsonschema_path.paths', 'jsonschema_path.readers', 'jsonschema_path.resolvers', 'jsonschema_path.retrievers', 'jsonschema_path.typing', 'jsonschema_path.utils']
IMPORT_CHECK = r"(?<![\w.])(?:jsonschema_path)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

JSONSCHEMA_PATH_HELP = [
    "# jsonschema_path - مكتبة jsonschema_path للغة APL",
]

_JSONSCHEMA_PATH_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _jsonschema_path_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in JSONSCHEMA_PATH_CONSTS:
        return JSONSCHEMA_PATH_CONSTS[word]
    if word in JSONSCHEMA_PATH_FUNCS:
        return JSONSCHEMA_PATH_FUNCS[word] + (open_paren or "")
    return match.group(0)


def JSONSCHEMA_PATH_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _JSONSCHEMA_PATH_TOKEN.sub(_jsonschema_path_replace, text)
