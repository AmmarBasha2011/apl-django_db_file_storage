"""مولّد تلقائياً — مكتبة django_db_file_storage لـ APL.

مكتبة db_file_storage للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية db_file_storage، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DJANGO_DB_FILE_STORAGE_FUNCS = {
    "دب_ملف_ستوراج_ستوراج_اسم_استثناء": "db_file_storage.storage.NameException",
    "دب_ملف_ستوراج_ستوراج_ثابت_موديل_داتاباس_ملف_ستوراج": "db_file_storage.storage.FixedModelDatabaseFileStorage",
    "دب_ملف_ستوراج_ستوراج_داتاباس_ملف_ستوراج": "db_file_storage.storage.DatabaseFileStorage",
    "دب_ملف_ستوراج_ستوراج_داتاباس_ملف_ستوراج_احذف": "db_file_storage.storage.DatabaseFileStorage.delete",
    "دب_ملف_ستوراج_ستوراج_داتاباس_ملف_ستوراج_ديكونستروكت": "db_file_storage.storage.DatabaseFileStorage.deconstruct",
    "دب_ملف_ستوراج_ستوراج_داتاباس_ملف_ستوراج_ورل": "db_file_storage.storage.DatabaseFileStorage.url",
    "دب_ملف_ستوراج_ستوراج_داتاباس_ملف_ستوراج_يكسيستس": "db_file_storage.storage.DatabaseFileStorage.exists",
    "دب_ملف_ستوراج_عروض_جلب_ملف": "db_file_storage.views.get_file",
    "دب_ملف_ستوراج_فورم_ويدجيتس_DB_ادمين_كليرابل_ملف_ينبوت": "db_file_storage.form_widgets.DBAdminClearableFileInput",
    "دب_ملف_ستوراج_فورم_ويدجيتس_DB_ادمين_كليرابل_ملف_ينبوت_جلب_كونتيكست": "db_file_storage.form_widgets.DBAdminClearableFileInput.get_context",
    "دب_ملف_ستوراج_فورم_ويدجيتس_DB_كليرابل_ملف_ينبوت": "db_file_storage.form_widgets.DBClearableFileInput",
    "دب_ملف_ستوراج_فورم_ويدجيتس_DB_كليرابل_ملف_ينبوت_جلب_كونتيكست": "db_file_storage.form_widgets.DBClearableFileInput.get_context",
    "دب_ملف_ستوراج_فورم_ويدجيتس_دب_ملف_ويدجيت": "db_file_storage.form_widgets.db_file_widget",
    "دب_ملف_ستوراج_موديل_وتيلس_احذف_ملف": "db_file_storage.model_utils.delete_file",
    "دب_ملف_ستوراج_موديل_وتيلس_احذف_ملف_يف_نيديد": "db_file_storage.model_utils.delete_file_if_needed",
}

DJANGO_DB_FILE_STORAGE_CONSTS = {
    "دب_ملف_ستوراج_ستوراج_NAME_فورمات_HINT": "db_file_storage.storage.NAME_FORMAT_HINT",
}

IMPORT_MODULES = ['db_file_storage', 'db_file_storage.form_widgets', 'db_file_storage.model_utils', 'db_file_storage.storage', 'db_file_storage.views']
IMPORT_CHECK = r"(?<![\w.])(?:db_file_storage)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DJANGO_DB_FILE_STORAGE_HELP = [
    "# django_db_file_storage - مكتبة db_file_storage للغة APL",
]

_DJANGO_DB_FILE_STORAGE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _django_db_file_storage_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DJANGO_DB_FILE_STORAGE_CONSTS:
        return DJANGO_DB_FILE_STORAGE_CONSTS[word]
    if word in DJANGO_DB_FILE_STORAGE_FUNCS:
        return DJANGO_DB_FILE_STORAGE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DJANGO_DB_FILE_STORAGE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DJANGO_DB_FILE_STORAGE_TOKEN.sub(_django_db_file_storage_replace, text)
