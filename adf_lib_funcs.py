"""مولّد تلقائياً — مكتبة adf_lib لـ APL.

مكتبة adf_lib للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية adf_lib، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ADF_LIB_FUNCS = {
    "ادف_ليب_كونستانتس_ينومس_تابل_ديسبلي_نمط": "adf_lib.constants.enums.TableDisplayMode",
    "ادف_ليب_كونستانتس_ينومس_تابل_لياوت": "adf_lib.constants.enums.TableLayout",
    "ادف_ليب_كونستانتس_ينومس_كونتينت_نوع": "adf_lib.constants.enums.ContentType",
    "ادف_ليب_كونستانتس_ينومس_مارك_نوع": "adf_lib.constants.enums.MarkType",
    "ادف_ليب_كونستانتس_ينومس_نص_نوع": "adf_lib.constants.enums.TextType",
    "ادف_ليب_كونستانتس_ينومس_نود_نوع": "adf_lib.constants.enums.NodeType",
    "ادف_ليب_كونستانتس_ينومس_هيدينج_ليفيل": "adf_lib.constants.enums.HeadingLevel",
    "ادف_ليب_موديلس_تابل_تابل": "adf_lib.models.table.Table",
    "ادف_ليب_موديلس_تابل_تابل_أضف_رو": "adf_lib.models.table.Table.add_row",
    "ادف_ليب_موديلس_تابل_تابل_إلى_قاموس": "adf_lib.models.table.Table.to_dict",
    "ادف_ليب_موديلس_تابل_تابل_سيل": "adf_lib.models.table.Table.cell",
    "ادف_ليب_موديلس_تابل_تابل_هيدير": "adf_lib.models.table.Table.header",
    "ادف_ليب_موديلس_دوكومينت_ADF": "adf_lib.models.document.ADF",
    "ادف_ليب_موديلس_دوكومينت_ADF_أضف": "adf_lib.models.document.ADF.add",
    "ادف_ليب_موديلس_دوكومينت_ADF_إلى_قاموس": "adf_lib.models.document.ADF.to_dict",
    "ادف_ليب_موديلس_لينك_لينك": "adf_lib.models.link.Link",
    "ادف_ليب_موديلس_لينك_لينك_إلى_مارك": "adf_lib.models.link.Link.to_mark",
    "ادف_ليب_موديلس_مارك_مارك": "adf_lib.models.mark.Mark",
    "ادف_ليب_موديلس_مارك_مارك_إلى_قاموس": "adf_lib.models.mark.Mark.to_dict",
    "ادف_ليب_موديلس_مارك_نورماليز_مارك": "adf_lib.models.mark.normalize_mark",
    "ادف_ليب_موديلس_مارك_نورماليز_ماركس": "adf_lib.models.mark.normalize_marks",
    "ادف_ليب_موديلس_نص_نص": "adf_lib.models.text.Text",
    "ادف_ليب_موديلس_نص_نص_باراجراف": "adf_lib.models.text.Text.paragraph",
    "ادف_ليب_موديلس_نص_نص_ميرج_باراجرافس": "adf_lib.models.text.Text.merge_paragraphs",
    "ادف_ليب_موديلس_نص_نص_هيدينج": "adf_lib.models.text.Text.heading",
    "ادف_ليب_موديلس_نود_نود": "adf_lib.models.node.Node",
    "ادف_ليب_موديلس_نود_نود_إلى_قاموس": "adf_lib.models.node.Node.to_dict",
    "ادف_ليب_يكسيبتيونس_فاليداتيون_ريكويريد_فيلد_خطأ": "adf_lib.exceptions.validation.RequiredFieldError",
    "ادف_ليب_يكسيبتيونس_فاليداتيون_فاليداتيون_خطأ": "adf_lib.exceptions.validation.ValidationError",
    "ادف_ليب_يكسيبتيونس_فاليداتيون_ينفاليد_مارك_خطأ": "adf_lib.exceptions.validation.InvalidMarkError",
    "ادف_ليب_يكسيبتيونس_فاليداتيون_ينفاليد_نود_خطأ": "adf_lib.exceptions.validation.InvalidNodeError",
}

ADF_LIB_CONSTS = {
    "ادف_ليب_موديلس_دوكومينت_TYPE_تشيكينج": "adf_lib.models.document.TYPE_CHECKING",
    "ادف_ليب_موديلس_نود_TYPE_تشيكينج": "adf_lib.models.node.TYPE_CHECKING",
}

IMPORT_MODULES = ['adf_lib', 'adf_lib.constants.enums', 'adf_lib.exceptions.validation', 'adf_lib.models.document', 'adf_lib.models.link', 'adf_lib.models.mark', 'adf_lib.models.node', 'adf_lib.models.table', 'adf_lib.models.text']
IMPORT_CHECK = r"(?<![\w.])(?:adf_lib)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ADF_LIB_HELP = [
    "# adf_lib - مكتبة adf_lib للغة APL",
]

_ADF_LIB_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _adf_lib_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ADF_LIB_CONSTS:
        return ADF_LIB_CONSTS[word]
    if word in ADF_LIB_FUNCS:
        return ADF_LIB_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ADF_LIB_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ADF_LIB_TOKEN.sub(_adf_lib_replace, text)
