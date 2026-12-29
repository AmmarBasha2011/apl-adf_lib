Last updated: 2026-12-11

# مكتبة adf_lib للغة APL

مكتبة adf_lib للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `adf_lib`.

## التثبيت

```
عمار مكتبة تحميل adf_lib
```

أو من داخل مشروعك:

```apl
استورد adf_lib
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `adf_lib`، فلازم تكون متسطبة:

```
pip install adf_lib
```

## الكلمات اللي بتضيفها

**33 عنصراً عربياً** (الدوال: 31، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ادف_ليب_كونستانتس_ينومس_تابل_ديسبلي_نمط` | `adf_lib.constants.enums.TableDisplayMode` | دالة |
| `ادف_ليب_كونستانتس_ينومس_تابل_لياوت` | `adf_lib.constants.enums.TableLayout` | دالة |
| `ادف_ليب_كونستانتس_ينومس_كونتينت_نوع` | `adf_lib.constants.enums.ContentType` | دالة |
| `ادف_ليب_كونستانتس_ينومس_مارك_نوع` | `adf_lib.constants.enums.MarkType` | دالة |
| `ادف_ليب_كونستانتس_ينومس_نص_نوع` | `adf_lib.constants.enums.TextType` | دالة |
| `ادف_ليب_كونستانتس_ينومس_نود_نوع` | `adf_lib.constants.enums.NodeType` | دالة |
| `ادف_ليب_كونستانتس_ينومس_هيدينج_ليفيل` | `adf_lib.constants.enums.HeadingLevel` | دالة |
| `ادف_ليب_موديلس_تابل_تابل` | `adf_lib.models.table.Table` | دالة |
| `ادف_ليب_موديلس_تابل_تابل_أضف_رو` | `adf_lib.models.table.Table.add_row` | دالة |
| `ادف_ليب_موديلس_تابل_تابل_إلى_قاموس` | `adf_lib.models.table.Table.to_dict` | دالة |
| `ادف_ليب_موديلس_تابل_تابل_سيل` | `adf_lib.models.table.Table.cell` | دالة |
| `ادف_ليب_موديلس_تابل_تابل_هيدير` | `adf_lib.models.table.Table.header` | دالة |
| `ادف_ليب_موديلس_دوكومينت_ADF` | `adf_lib.models.document.ADF` | دالة |
| `ادف_ليب_موديلس_دوكومينت_ADF_أضف` | `adf_lib.models.document.ADF.add` | دالة |
| `ادف_ليب_موديلس_دوكومينت_ADF_إلى_قاموس` | `adf_lib.models.document.ADF.to_dict` | دالة |
| `ادف_ليب_موديلس_لينك_لينك` | `adf_lib.models.link.Link` | دالة |
| `ادف_ليب_موديلس_لينك_لينك_إلى_مارك` | `adf_lib.models.link.Link.to_mark` | دالة |
| `ادف_ليب_موديلس_مارك_مارك` | `adf_lib.models.mark.Mark` | دالة |
| `ادف_ليب_موديلس_مارك_مارك_إلى_قاموس` | `adf_lib.models.mark.Mark.to_dict` | دالة |
| `ادف_ليب_موديلس_مارك_نورماليز_مارك` | `adf_lib.models.mark.normalize_mark` | دالة |
| `ادف_ليب_موديلس_مارك_نورماليز_ماركس` | `adf_lib.models.mark.normalize_marks` | دالة |
| `ادف_ليب_موديلس_نص_نص` | `adf_lib.models.text.Text` | دالة |
| `ادف_ليب_موديلس_نص_نص_باراجراف` | `adf_lib.models.text.Text.paragraph` | دالة |
| `ادف_ليب_موديلس_نص_نص_ميرج_باراجرافس` | `adf_lib.models.text.Text.merge_paragraphs` | دالة |
| `ادف_ليب_موديلس_نص_نص_هيدينج` | `adf_lib.models.text.Text.heading` | دالة |
| `ادف_ليب_موديلس_نود_نود` | `adf_lib.models.node.Node` | دالة |
| `ادف_ليب_موديلس_نود_نود_إلى_قاموس` | `adf_lib.models.node.Node.to_dict` | دالة |
| `ادف_ليب_يكسيبتيونس_فاليداتيون_ريكويريد_فيلد_خطأ` | `adf_lib.exceptions.validation.RequiredFieldError` | دالة |
| `ادف_ليب_يكسيبتيونس_فاليداتيون_فاليداتيون_خطأ` | `adf_lib.exceptions.validation.ValidationError` | دالة |
| `ادف_ليب_يكسيبتيونس_فاليداتيون_ينفاليد_مارك_خطأ` | `adf_lib.exceptions.validation.InvalidMarkError` | دالة |
| `ادف_ليب_يكسيبتيونس_فاليداتيون_ينفاليد_نود_خطأ` | `adf_lib.exceptions.validation.InvalidNodeError` | دالة |
| `ادف_ليب_موديلس_دوكومينت_TYPE_تشيكينج` | `adf_lib.models.document.TYPE_CHECKING` | ثابت |
| `ادف_ليب_موديلس_نود_TYPE_تشيكينج` | `adf_lib.models.node.TYPE_CHECKING` | ثابت |
