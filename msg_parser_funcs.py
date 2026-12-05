"""مولّد تلقائياً — مكتبة msg_parser لـ APL.

مكتبة msg_parser للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية msg_parser، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MSG_PARSER_FUNCS = {
    "مسج_بارسير_بروبيرتيس_مس_بروبس_جينيراتور_جينيرات_بيانات_يد_نوع_مابينج": "msg_parser.properties.ms_props_generator.generate_data_id_type_mapping",
    "مسج_بارسير_بروبيرتيس_مس_بروبس_جينيراتور_جينيرات_ماستير_بروبيرتيس": "msg_parser.properties.ms_props_generator.generate_master_properties",
    "مسج_بارسير_بروبيرتيس_مس_بروبس_جينيراتور_جينيرات_يد_اسم_مابينج": "msg_parser.properties.ms_props_generator.generate_id_name_mapping",
    "مسج_بارسير_بيانات_موديلس_بيانات_موديل": "msg_parser.data_models.DataModel",
    "مسج_بارسير_بيانات_موديلس_بيانات_موديل_بتيب_بولين": "msg_parser.data_models.DataModel.PtypBoolean",
    "مسج_بارسير_بيانات_موديلس_بيانات_موديل_بتيب_بيناري": "msg_parser.data_models.DataModel.PtypBinary",
    "مسج_بارسير_بيانات_موديلس_بيانات_موديل_بتيب_جويد": "msg_parser.data_models.DataModel.PtypGuid",
    "مسج_بارسير_بيانات_موديلس_بيانات_موديل_بتيب_خطأ_كود": "msg_parser.data_models.DataModel.PtypErrorCode",
    "مسج_بارسير_بيانات_موديلس_بيانات_موديل_بتيب_رول_اكتيون": "msg_parser.data_models.DataModel.PtypRuleAction",
    "مسج_بارسير_بيانات_موديلس_بيانات_موديل_بتيب_ريستريكتيون": "msg_parser.data_models.DataModel.PtypRestriction",
    "مسج_بارسير_بيانات_موديلس_بيانات_موديل_بتيب_سيرفير_يد": "msg_parser.data_models.DataModel.PtypServerId",
    "مسج_بارسير_بيانات_موديلس_بيانات_موديل_بتيب_فلوتينج_32": "msg_parser.data_models.DataModel.PtypFloating32",
    "مسج_بارسير_بيانات_موديلس_بيانات_موديل_بتيب_فلوتينج_64": "msg_parser.data_models.DataModel.PtypFloating64",
    "مسج_بارسير_بيانات_موديلس_بيانات_موديل_بتيب_فلوتينج_وقت": "msg_parser.data_models.DataModel.PtypFloatingTime",
    "مسج_بارسير_بيانات_موديلس_بيانات_موديل_بتيب_كورينسي": "msg_parser.data_models.DataModel.PtypCurrency",
    "مسج_بارسير_بيانات_موديلس_بيانات_موديل_بتيب_مولتيبل_بيناري": "msg_parser.data_models.DataModel.PtypMultipleBinary",
    "مسج_بارسير_بيانات_موديلس_بيانات_موديل_بتيب_مولتيبل_جويد": "msg_parser.data_models.DataModel.PtypMultipleGuid",
    "مسج_بارسير_بيانات_موديلس_بيانات_موديل_بتيب_مولتيبل_فلوتينج_32": "msg_parser.data_models.DataModel.PtypMultipleFloating32",
    "مسج_بارسير_بيانات_موديلس_بيانات_موديل_بتيب_مولتيبل_فلوتينج_64": "msg_parser.data_models.DataModel.PtypMultipleFloating64",
    "مسج_بارسير_بيانات_موديلس_بيانات_موديل_بتيب_مولتيبل_فلوتينج_وقت": "msg_parser.data_models.DataModel.PtypMultipleFloatingTime",
    "مسج_بارسير_بيانات_موديلس_بيانات_موديل_بتيب_مولتيبل_كورينسي": "msg_parser.data_models.DataModel.PtypMultipleCurrency",
    "مسج_بارسير_بيانات_موديلس_بيانات_موديل_بتيب_مولتيبل_نص": "msg_parser.data_models.DataModel.PtypMultipleString",
    "مسج_بارسير_بيانات_موديلس_بيانات_موديل_بتيب_مولتيبل_نص_8": "msg_parser.data_models.DataModel.PtypMultipleString8",
    "مسج_بارسير_بيانات_موديلس_بيانات_موديل_بتيب_مولتيبل_وقت": "msg_parser.data_models.DataModel.PtypMultipleTime",
    "مسج_بارسير_بيانات_موديلس_بيانات_موديل_بتيب_مولتيبل_ينتيجير_16": "msg_parser.data_models.DataModel.PtypMultipleInteger16",
    "مسج_بارسير_بيانات_موديلس_بيانات_موديل_بتيب_مولتيبل_ينتيجير_32": "msg_parser.data_models.DataModel.PtypMultipleInteger32",
    "مسج_بارسير_بيانات_موديلس_بيانات_موديل_بتيب_مولتيبل_ينتيجير_64": "msg_parser.data_models.DataModel.PtypMultipleInteger64",
    "مسج_بارسير_بيانات_موديلس_بيانات_موديل_بتيب_نص": "msg_parser.data_models.DataModel.PtypString",
    "مسج_بارسير_بيانات_موديلس_بيانات_موديل_بتيب_نص_8": "msg_parser.data_models.DataModel.PtypString8",
    "مسج_بارسير_بيانات_موديلس_بيانات_موديل_بتيب_نول": "msg_parser.data_models.DataModel.PtypNull",
    "مسج_بارسير_بيانات_موديلس_بيانات_موديل_بتيب_وبجيكت": "msg_parser.data_models.DataModel.PtypObject",
    "مسج_بارسير_بيانات_موديلس_بيانات_موديل_بتيب_وقت": "msg_parser.data_models.DataModel.PtypTime",
    "مسج_بارسير_بيانات_موديلس_بيانات_موديل_بتيب_ونسبيسيفيد": "msg_parser.data_models.DataModel.PtypUnspecified",
    "مسج_بارسير_بيانات_موديلس_بيانات_موديل_بتيب_ينتيجير_16": "msg_parser.data_models.DataModel.PtypInteger16",
    "مسج_بارسير_بيانات_موديلس_بيانات_موديل_بتيب_ينتيجير_32": "msg_parser.data_models.DataModel.PtypInteger32",
    "مسج_بارسير_بيانات_موديلس_بيانات_موديل_بتيب_ينتيجير_64": "msg_parser.data_models.DataModel.PtypInteger64",
    "مسج_بارسير_بيانات_موديلس_بيانات_موديل_جلب_قيمة": "msg_parser.data_models.DataModel.get_value",
    "مسج_بارسير_بيانات_موديلس_بيانات_موديل_لوكوب_بيانات_نوع_اسم": "msg_parser.data_models.DataModel.lookup_data_type_name",
    "مسج_بارسير_بيانات_موديلس_جلب_فلوتينج_وقت": "msg_parser.data_models.get_floating_time",
    "مسج_بارسير_بيانات_موديلس_جلب_مولتي_قيمة_وفسيتس": "msg_parser.data_models.get_multi_value_offsets",
    "مسج_بارسير_بيانات_موديلس_جلب_وقت": "msg_parser.data_models.get_time",
    "مسج_بارسير_كلي_إنشاء_بارسير": "msg_parser.cli.create_parser",
    "مسج_بارسير_كلي_فول_باثس": "msg_parser.cli.FullPaths",
    "مسج_بارسير_كلي_مين": "msg_parser.cli.main",
    "مسج_بارسير_كلي_هل_دير": "msg_parser.cli.is_dir",
    "مسج_بارسير_مسج_بارسير_اتاتشمينت": "msg_parser.msg_parser.Attachment",
    "مسج_بارسير_مسج_بارسير_بارس_يميل_هيديرس": "msg_parser.msg_parser.parse_email_headers",
    "مسج_بارسير_مسج_بارسير_ريسيبينت": "msg_parser.msg_parser.Recipient",
    "مسج_بارسير_مسج_بارسير_فورمات_حجم": "msg_parser.msg_parser.format_size",
    "مسج_بارسير_مسج_بارسير_مس_وكس_ميساج": "msg_parser.msg_parser.MsOxMessage",
    "مسج_بارسير_مسج_بارسير_مس_وكس_ميساج_جلب_بروبيرتيس": "msg_parser.msg_parser.MsOxMessage.get_properties",
    "مسج_بارسير_مسج_بارسير_مس_وكس_ميساج_جلب_بروبيرتيس_اس_قاموس": "msg_parser.msg_parser.MsOxMessage.get_properties_as_dict",
    "مسج_بارسير_مسج_بارسير_مس_وكس_ميساج_جلب_ميساج_اس_جسون": "msg_parser.msg_parser.MsOxMessage.get_message_as_json",
    "مسج_بارسير_مسج_بارسير_مس_وكس_ميساج_جلب_يميل_ميم_كونتينت": "msg_parser.msg_parser.MsOxMessage.get_email_mime_content",
    "مسج_بارسير_مسج_بارسير_مس_وكس_ميساج_ساف_يميل_ملف": "msg_parser.msg_parser.MsOxMessage.save_email_file",
    "مسج_بارسير_مسج_بارسير_مس_وكس_ميساج_هل_فاليد_مسج_ملف": "msg_parser.msg_parser.MsOxMessage.is_valid_msg_file",
    "مسج_بارسير_مسج_بارسير_ميساج": "msg_parser.msg_parser.Message",
    "مسج_بارسير_مسج_بارسير_ميساج_اس_قاموس": "msg_parser.msg_parser.Message.as_dict",
    "مسج_بارسير_يميل_بويلدير_سطّح_قائمة": "msg_parser.email_builder.flatten_list",
    "مسج_بارسير_يميل_بويلدير_نورماليز": "msg_parser.email_builder.normalize",
    "مسج_بارسير_يميل_بويلدير_يميل_فورماتير": "msg_parser.email_builder.EmailFormatter",
    "مسج_بارسير_يميل_بويلدير_يميل_فورماتير_بويلد_يميل": "msg_parser.email_builder.EmailFormatter.build_email",
    "مسج_بارسير_يميل_بويلدير_يميل_فورماتير_ساف_ملف": "msg_parser.email_builder.EmailFormatter.save_file",
}

MSG_PARSER_CONSTS = {
    "مسج_بارسير_مسج_بارسير_TOP_LEVEL_هيدير_SIZE": "msg_parser.msg_parser.TOP_LEVEL_HEADER_SIZE",
    "مسج_بارسير_مسج_بارسير_اتاتشمينت_هيدير_SIZE": "msg_parser.msg_parser.ATTACHMENT_HEADER_SIZE",
    "مسج_بارسير_مسج_بارسير_ريسيبينت_هيدير_SIZE": "msg_parser.msg_parser.RECIPIENT_HEADER_SIZE",
    "مسج_بارسير_مسج_بارسير_يمبيديد_MSG_هيدير_SIZE": "msg_parser.msg_parser.EMBEDDED_MSG_HEADER_SIZE",
}

IMPORT_MODULES = ['msg_parser', 'msg_parser.cli', 'msg_parser.data_models', 'msg_parser.email_builder', 'msg_parser.msg_parser', 'msg_parser.properties.ms_props_generator']
IMPORT_CHECK = r"(?<![\w.])(?:msg_parser)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MSG_PARSER_HELP = [
    "# msg_parser - مكتبة msg_parser للغة APL",
]

_MSG_PARSER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _msg_parser_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MSG_PARSER_CONSTS:
        return MSG_PARSER_CONSTS[word]
    if word in MSG_PARSER_FUNCS:
        return MSG_PARSER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MSG_PARSER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MSG_PARSER_TOKEN.sub(_msg_parser_replace, text)
