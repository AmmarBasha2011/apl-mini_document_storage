"""مولّد تلقائياً — مكتبة mini_document_storage لـ APL.

مكتبة mini_document_storage للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mini_document_storage، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MINI_DOCUMENT_STORAGE_FUNCS = {
    "ميني_دوكومينت_ستوراج_كلينت_MDS_دوكومينت_MDS_دوكومينت": "mini_document_storage.client.MDSDocument.MDSDocument",
    "ميني_دوكومينت_ستوراج_كلينت_MDS_دوكومينت_MDS_دوكومينت_إنشاء_معلومات": "mini_document_storage.client.MDSDocument.MDSDocument.create_info",
    "ميني_دوكومينت_ستوراج_كلينت_MDS_دوكومينت_MDS_دوكومينت_اتاتشمينتس": "mini_document_storage.client.MDSDocument.MDSDocument.attachments",
    "ميني_دوكومينت_ستوراج_كلينت_MDS_دوكومينت_MDS_دوكومينت_توجل_هل_اكتيف": "mini_document_storage.client.MDSDocument.MDSDocument.toggle_is_active",
    "ميني_دوكومينت_ستوراج_كلينت_MDS_دوكومينت_MDS_دوكومينت_حدّث_فروم_إنشاء": "mini_document_storage.client.MDSDocument.MDSDocument.update_from_create",
    "ميني_دوكومينت_ستوراج_كلينت_MDS_دوكومينت_MDS_دوكومينت_حدّث_فروم_حدّث": "mini_document_storage.client.MDSDocument.MDSDocument.update_from_update",
    "ميني_دوكومينت_ستوراج_كلينت_MDS_دوكومينت_MDS_دوكومينت_حدّث_معلومات": "mini_document_storage.client.MDSDocument.MDSDocument.update_info",
    "ميني_دوكومينت_ستوراج_كلينت_MDS_دوكومينت_MDS_دوكومينت_ضبط": "mini_document_storage.client.MDSDocument.MDSDocument.set",
    "ميني_دوكومينت_ستوراج_كلينت_MDS_دوكومينت_MDS_دوكومينت_ضبط_اكتيف": "mini_document_storage.client.MDSDocument.MDSDocument.set_active",
    "ميني_دوكومينت_ستوراج_كلينت_MDS_دوكومينت_MDS_دوكومينت_قيمة": "mini_document_storage.client.MDSDocument.MDSDocument.value",
    "ميني_دوكومينت_ستوراج_كلينت_MDS_دوكومينت_MDS_دوكومينت_نوت_بروبيرتي_تشانجيد": "mini_document_storage.client.MDSDocument.MDSDocument.note_property_changed",
    "ميني_دوكومينت_ستوراج_كلينت_MDS_كلينت_MDS_كلينت": "mini_document_storage.client.MDSClient.MDSClient",
    "ميني_دوكومينت_ستوراج_كلينت_MDS_كلينت_MDS_كلينت_أغلق": "mini_document_storage.client.MDSClient.MDSClient.close",
    "ميني_دوكومينت_ستوراج_كلينت_MDS_كلينت_MDS_كلينت_احذف": "mini_document_storage.client.MDSClient.MDSClient.delete",
    "ميني_دوكومينت_ستوراج_كلينت_MDS_كلينت_MDS_كلينت_اسوسياتيون_جلب_دوكومينت_طبّق_إلى": "mini_document_storage.client.MDSClient.MDSClient.association_get_document_map_to",
    "ميني_دوكومينت_ستوراج_كلينت_MDS_كلينت_MDS_كلينت_اسوسياتيون_جلب_دوكومينت_طبّق_فروم": "mini_document_storage.client.MDSClient.MDSClient.association_get_document_map_from",
    "ميني_دوكومينت_ستوراج_كلينت_MDS_كلينت_MDS_كلينت_اسوسياتيون_جلب_دوكومينت_يد_طبّق_إلى": "mini_document_storage.client.MDSClient.MDSClient.association_get_document_id_map_to",
    "ميني_دوكومينت_ستوراج_كلينت_MDS_كلينت_MDS_كلينت_اسوسياتيون_جلب_دوكومينت_يد_طبّق_فروم": "mini_document_storage.client.MDSClient.MDSClient.association_get_document_id_map_from",
    "ميني_دوكومينت_ستوراج_كلينت_MDS_كلينت_MDS_كلينت_اسوسياتيون_جلب_دوكومينت_ينفوس": "mini_document_storage.client.MDSClient.MDSClient.association_get_document_infos",
    "ميني_دوكومينت_ستوراج_كلينت_MDS_كلينت_MDS_كلينت_اسوسياتيون_جلب_دوكومينت_ينفوس_إلى": "mini_document_storage.client.MDSClient.MDSClient.association_get_document_infos_to",
    "ميني_دوكومينت_ستوراج_كلينت_MDS_كلينت_MDS_كلينت_اسوسياتيون_جلب_دوكومينت_ينفوس_فروم": "mini_document_storage.client.MDSClient.MDSClient.association_get_document_infos_from",
    "ميني_دوكومينت_ستوراج_كلينت_MDS_كلينت_MDS_كلينت_اسوسياتيون_جلب_دوكومينتس_إلى": "mini_document_storage.client.MDSClient.MDSClient.association_get_documents_to",
    "ميني_دوكومينت_ستوراج_كلينت_MDS_كلينت_MDS_كلينت_اسوسياتيون_جلب_دوكومينتس_فروم": "mini_document_storage.client.MDSClient.MDSClient.association_get_documents_from",
    "ميني_دوكومينت_ستوراج_كلينت_MDS_كلينت_MDS_كلينت_اسوسياتيون_جلب_قيمة": "mini_document_storage.client.MDSClient.MDSClient.association_get_value",
    "ميني_دوكومينت_ستوراج_كلينت_MDS_كلينت_MDS_كلينت_اسوسياتيون_حدّث": "mini_document_storage.client.MDSClient.MDSClient.association_update",
    "ميني_دوكومينت_ستوراج_كلينت_MDS_كلينت_MDS_كلينت_اسوسياتيون_ريجيستير": "mini_document_storage.client.MDSClient.MDSClient.association_register",
    "ميني_دوكومينت_ستوراج_كلينت_MDS_كلينت_MDS_كلينت_باتش": "mini_document_storage.client.MDSClient.MDSClient.patch",
    "ميني_دوكومينت_ستوراج_كلينت_MDS_كلينت_MDS_كلينت_بروسيس_ريسبونس": "mini_document_storage.client.MDSClient.MDSClient.process_response",
    "ميني_دوكومينت_ستوراج_كلينت_MDS_كلينت_MDS_كلينت_بوت": "mini_document_storage.client.MDSClient.MDSClient.put",
    "ميني_دوكومينت_ستوراج_كلينت_MDS_كلينت_MDS_كلينت_بوست": "mini_document_storage.client.MDSClient.MDSClient.post",
    "ميني_دوكومينت_ستوراج_كلينت_MDS_كلينت_MDS_كلينت_جلب_بايتات": "mini_document_storage.client.MDSClient.MDSClient.get_bytes",
    "ميني_دوكومينت_ستوراج_كلينت_MDS_كلينت_MDS_كلينت_جلب_جسون": "mini_document_storage.client.MDSClient.MDSClient.get_json",
    "ميني_دوكومينت_ستوراج_كلينت_MDS_كلينت_MDS_كلينت_دوكومينت_إنشاء": "mini_document_storage.client.MDSClient.MDSClient.document_create",
    "ميني_دوكومينت_ستوراج_كلينت_MDS_كلينت_MDS_كلينت_دوكومينت_اتاتشمينت_أضف": "mini_document_storage.client.MDSClient.MDSClient.document_attachment_add",
    "ميني_دوكومينت_ستوراج_كلينت_MDS_كلينت_MDS_كلينت_دوكومينت_اتاتشمينت_احذف": "mini_document_storage.client.MDSClient.MDSClient.document_attachment_remove",
    "ميني_دوكومينت_ستوراج_كلينت_MDS_كلينت_MDS_كلينت_دوكومينت_اتاتشمينت_جلب": "mini_document_storage.client.MDSClient.MDSClient.document_attachment_get",
    "ميني_دوكومينت_ستوراج_كلينت_MDS_كلينت_MDS_كلينت_دوكومينت_اتاتشمينت_حدّث": "mini_document_storage.client.MDSClient.MDSClient.document_attachment_update",
    "ميني_دوكومينت_ستوراج_كلينت_MDS_كلينت_MDS_كلينت_دوكومينت_جلب": "mini_document_storage.client.MDSClient.MDSClient.document_get",
    "ميني_دوكومينت_ستوراج_كلينت_MDS_كلينت_MDS_كلينت_دوكومينت_جلب_سينك_ريفيسيون": "mini_document_storage.client.MDSClient.MDSClient.document_get_since_revision",
    "ميني_دوكومينت_ستوراج_كلينت_MDS_كلينت_MDS_كلينت_دوكومينت_جلب_عدد": "mini_document_storage.client.MDSClient.MDSClient.document_get_count",
    "ميني_دوكومينت_ستوراج_كلينت_MDS_كلينت_MDS_كلينت_دوكومينت_جلب_كل_سينك_ريفيسيون": "mini_document_storage.client.MDSClient.MDSClient.document_get_all_since_revision",
    "ميني_دوكومينت_ستوراج_كلينت_MDS_كلينت_MDS_كلينت_دوكومينت_حدّث": "mini_document_storage.client.MDSClient.MDSClient.document_update",
    "ميني_دوكومينت_ستوراج_كلينت_MDS_كلينت_MDS_كلينت_ديكود_كونتينت_مدى": "mini_document_storage.client.MDSClient.MDSClient.decode_content_range",
    "ميني_دوكومينت_ستوراج_كلينت_MDS_كلينت_MDS_كلينت_ذاكرة_مؤقتة_جلب_ستاتوس": "mini_document_storage.client.MDSClient.MDSClient.cache_get_status",
    "ميني_دوكومينت_ستوراج_كلينت_MDS_كلينت_MDS_كلينت_ذاكرة_مؤقتة_جلب_قيم": "mini_document_storage.client.MDSClient.MDSClient.cache_get_values",
    "ميني_دوكومينت_ستوراج_كلينت_MDS_كلينت_MDS_كلينت_ذاكرة_مؤقتة_ريجيستير": "mini_document_storage.client.MDSClient.MDSClient.cache_register",
    "ميني_دوكومينت_ستوراج_كلينت_MDS_كلينت_MDS_كلينت_ضبط_دوكومينت_ستوراج_يد": "mini_document_storage.client.MDSClient.MDSClient.set_document_storage_id",
    "ميني_دوكومينت_ستوراج_كلينت_MDS_كلينت_MDS_كلينت_ضبط_هيديرس": "mini_document_storage.client.MDSClient.MDSClient.set_headers",
    "ميني_دوكومينت_ستوراج_كلينت_MDS_كلينت_MDS_كلينت_فهرس_جلب_دوكومينت_ينفوس": "mini_document_storage.client.MDSClient.MDSClient.index_get_document_infos",
    "ميني_دوكومينت_ستوراج_كلينت_MDS_كلينت_MDS_كلينت_فهرس_جلب_دوكومينتس": "mini_document_storage.client.MDSClient.MDSClient.index_get_documents",
    "ميني_دوكومينت_ستوراج_كلينت_MDS_كلينت_MDS_كلينت_فهرس_جلب_ستاتوس": "mini_document_storage.client.MDSClient.MDSClient.index_get_status",
    "ميني_دوكومينت_ستوراج_كلينت_MDS_كلينت_MDS_كلينت_فهرس_ريجيستير": "mini_document_storage.client.MDSClient.MDSClient.index_register",
    "ميني_دوكومينت_ستوراج_كلينت_MDS_كلينت_MDS_كلينت_كوليكتيون_جلب_دوكومينت_عدد": "mini_document_storage.client.MDSClient.MDSClient.collection_get_document_count",
    "ميني_دوكومينت_ستوراج_كلينت_MDS_كلينت_MDS_كلينت_كوليكتيون_جلب_دوكومينت_ينفوس": "mini_document_storage.client.MDSClient.MDSClient.collection_get_document_infos",
    "ميني_دوكومينت_ستوراج_كلينت_MDS_كلينت_MDS_كلينت_كوليكتيون_جلب_دوكومينتس": "mini_document_storage.client.MDSClient.MDSClient.collection_get_documents",
    "ميني_دوكومينت_ستوراج_كلينت_MDS_كلينت_MDS_كلينت_كوليكتيون_جلب_كل_دوكومينت_ينفوس": "mini_document_storage.client.MDSClient.MDSClient.collection_get_all_document_infos",
    "ميني_دوكومينت_ستوراج_كلينت_MDS_كلينت_MDS_كلينت_كوليكتيون_جلب_كل_دوكومينتس": "mini_document_storage.client.MDSClient.MDSClient.collection_get_all_documents",
    "ميني_دوكومينت_ستوراج_كلينت_MDS_كلينت_MDS_كلينت_كوليكتيون_ريجيستير": "mini_document_storage.client.MDSClient.MDSClient.collection_register",
    "ميني_دوكومينت_ستوراج_كلينت_MDS_كلينت_MDS_كلينت_معلومات_جلب": "mini_document_storage.client.MDSClient.MDSClient.info_get",
    "ميني_دوكومينت_ستوراج_كلينت_MDS_كلينت_MDS_كلينت_معلومات_ضبط": "mini_document_storage.client.MDSClient.MDSClient.info_set",
    "ميني_دوكومينت_ستوراج_كلينت_MDS_كلينت_MDS_كلينت_ينتيرنال_ضبط": "mini_document_storage.client.MDSClient.MDSClient.internal_set",
}

MINI_DOCUMENT_STORAGE_CONSTS = {
}

IMPORT_MODULES = ['mini_document_storage', 'mini_document_storage.client.MDSClient', 'mini_document_storage.client.MDSDocument']
IMPORT_CHECK = r"(?<![\w.])(?:mini_document_storage)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MINI_DOCUMENT_STORAGE_HELP = [
    "# mini_document_storage - مكتبة mini_document_storage للغة APL",
]

_MINI_DOCUMENT_STORAGE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mini_document_storage_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MINI_DOCUMENT_STORAGE_CONSTS:
        return MINI_DOCUMENT_STORAGE_CONSTS[word]
    if word in MINI_DOCUMENT_STORAGE_FUNCS:
        return MINI_DOCUMENT_STORAGE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MINI_DOCUMENT_STORAGE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MINI_DOCUMENT_STORAGE_TOKEN.sub(_mini_document_storage_replace, text)
