Last updated: 2026-12-05

# مكتبة msg_parser للغة APL

مكتبة msg_parser للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `msg_parser`.

## التثبيت

```
عمار مكتبة تحميل msg_parser
```

أو من داخل مشروعك:

```apl
استورد msg_parser
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `msg_parser`، فلازم تكون متسطبة:

```
pip install msg-parser
```

## الكلمات اللي بتضيفها

**67 عنصراً عربياً** (الدوال: 63، الثوابت: 4).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `مسج_بارسير_بروبيرتيس_مس_بروبس_جينيراتور_جينيرات_بيانات_يد_نوع_مابينج` | `msg_parser.properties.ms_props_generator.generate_data_id_type_mapping` | دالة |
| `مسج_بارسير_بروبيرتيس_مس_بروبس_جينيراتور_جينيرات_ماستير_بروبيرتيس` | `msg_parser.properties.ms_props_generator.generate_master_properties` | دالة |
| `مسج_بارسير_بروبيرتيس_مس_بروبس_جينيراتور_جينيرات_يد_اسم_مابينج` | `msg_parser.properties.ms_props_generator.generate_id_name_mapping` | دالة |
| `مسج_بارسير_بيانات_موديلس_بيانات_موديل` | `msg_parser.data_models.DataModel` | دالة |
| `مسج_بارسير_بيانات_موديلس_بيانات_موديل_بتيب_بولين` | `msg_parser.data_models.DataModel.PtypBoolean` | دالة |
| `مسج_بارسير_بيانات_موديلس_بيانات_موديل_بتيب_بيناري` | `msg_parser.data_models.DataModel.PtypBinary` | دالة |
| `مسج_بارسير_بيانات_موديلس_بيانات_موديل_بتيب_جويد` | `msg_parser.data_models.DataModel.PtypGuid` | دالة |
| `مسج_بارسير_بيانات_موديلس_بيانات_موديل_بتيب_خطأ_كود` | `msg_parser.data_models.DataModel.PtypErrorCode` | دالة |
| `مسج_بارسير_بيانات_موديلس_بيانات_موديل_بتيب_رول_اكتيون` | `msg_parser.data_models.DataModel.PtypRuleAction` | دالة |
| `مسج_بارسير_بيانات_موديلس_بيانات_موديل_بتيب_ريستريكتيون` | `msg_parser.data_models.DataModel.PtypRestriction` | دالة |
| `مسج_بارسير_بيانات_موديلس_بيانات_موديل_بتيب_سيرفير_يد` | `msg_parser.data_models.DataModel.PtypServerId` | دالة |
| `مسج_بارسير_بيانات_موديلس_بيانات_موديل_بتيب_فلوتينج_32` | `msg_parser.data_models.DataModel.PtypFloating32` | دالة |
| `مسج_بارسير_بيانات_موديلس_بيانات_موديل_بتيب_فلوتينج_64` | `msg_parser.data_models.DataModel.PtypFloating64` | دالة |
| `مسج_بارسير_بيانات_موديلس_بيانات_موديل_بتيب_فلوتينج_وقت` | `msg_parser.data_models.DataModel.PtypFloatingTime` | دالة |
| `مسج_بارسير_بيانات_موديلس_بيانات_موديل_بتيب_كورينسي` | `msg_parser.data_models.DataModel.PtypCurrency` | دالة |
| `مسج_بارسير_بيانات_موديلس_بيانات_موديل_بتيب_مولتيبل_بيناري` | `msg_parser.data_models.DataModel.PtypMultipleBinary` | دالة |
| `مسج_بارسير_بيانات_موديلس_بيانات_موديل_بتيب_مولتيبل_جويد` | `msg_parser.data_models.DataModel.PtypMultipleGuid` | دالة |
| `مسج_بارسير_بيانات_موديلس_بيانات_موديل_بتيب_مولتيبل_فلوتينج_32` | `msg_parser.data_models.DataModel.PtypMultipleFloating32` | دالة |
| `مسج_بارسير_بيانات_موديلس_بيانات_موديل_بتيب_مولتيبل_فلوتينج_64` | `msg_parser.data_models.DataModel.PtypMultipleFloating64` | دالة |
| `مسج_بارسير_بيانات_موديلس_بيانات_موديل_بتيب_مولتيبل_فلوتينج_وقت` | `msg_parser.data_models.DataModel.PtypMultipleFloatingTime` | دالة |
| `مسج_بارسير_بيانات_موديلس_بيانات_موديل_بتيب_مولتيبل_كورينسي` | `msg_parser.data_models.DataModel.PtypMultipleCurrency` | دالة |
| `مسج_بارسير_بيانات_موديلس_بيانات_موديل_بتيب_مولتيبل_نص` | `msg_parser.data_models.DataModel.PtypMultipleString` | دالة |
| `مسج_بارسير_بيانات_موديلس_بيانات_موديل_بتيب_مولتيبل_نص_8` | `msg_parser.data_models.DataModel.PtypMultipleString8` | دالة |
| `مسج_بارسير_بيانات_موديلس_بيانات_موديل_بتيب_مولتيبل_وقت` | `msg_parser.data_models.DataModel.PtypMultipleTime` | دالة |
| `مسج_بارسير_بيانات_موديلس_بيانات_موديل_بتيب_مولتيبل_ينتيجير_16` | `msg_parser.data_models.DataModel.PtypMultipleInteger16` | دالة |
| `مسج_بارسير_بيانات_موديلس_بيانات_موديل_بتيب_مولتيبل_ينتيجير_32` | `msg_parser.data_models.DataModel.PtypMultipleInteger32` | دالة |
| `مسج_بارسير_بيانات_موديلس_بيانات_موديل_بتيب_مولتيبل_ينتيجير_64` | `msg_parser.data_models.DataModel.PtypMultipleInteger64` | دالة |
| `مسج_بارسير_بيانات_موديلس_بيانات_موديل_بتيب_نص` | `msg_parser.data_models.DataModel.PtypString` | دالة |
| `مسج_بارسير_بيانات_موديلس_بيانات_موديل_بتيب_نص_8` | `msg_parser.data_models.DataModel.PtypString8` | دالة |
| `مسج_بارسير_بيانات_موديلس_بيانات_موديل_بتيب_نول` | `msg_parser.data_models.DataModel.PtypNull` | دالة |
| `مسج_بارسير_بيانات_موديلس_بيانات_موديل_بتيب_وبجيكت` | `msg_parser.data_models.DataModel.PtypObject` | دالة |
| `مسج_بارسير_بيانات_موديلس_بيانات_موديل_بتيب_وقت` | `msg_parser.data_models.DataModel.PtypTime` | دالة |
| `مسج_بارسير_بيانات_موديلس_بيانات_موديل_بتيب_ونسبيسيفيد` | `msg_parser.data_models.DataModel.PtypUnspecified` | دالة |
| `مسج_بارسير_بيانات_موديلس_بيانات_موديل_بتيب_ينتيجير_16` | `msg_parser.data_models.DataModel.PtypInteger16` | دالة |
| `مسج_بارسير_بيانات_موديلس_بيانات_موديل_بتيب_ينتيجير_32` | `msg_parser.data_models.DataModel.PtypInteger32` | دالة |
| `مسج_بارسير_بيانات_موديلس_بيانات_موديل_بتيب_ينتيجير_64` | `msg_parser.data_models.DataModel.PtypInteger64` | دالة |
| `مسج_بارسير_بيانات_موديلس_بيانات_موديل_جلب_قيمة` | `msg_parser.data_models.DataModel.get_value` | دالة |
| `مسج_بارسير_بيانات_موديلس_بيانات_موديل_لوكوب_بيانات_نوع_اسم` | `msg_parser.data_models.DataModel.lookup_data_type_name` | دالة |
| `مسج_بارسير_بيانات_موديلس_جلب_فلوتينج_وقت` | `msg_parser.data_models.get_floating_time` | دالة |
| `مسج_بارسير_بيانات_موديلس_جلب_مولتي_قيمة_وفسيتس` | `msg_parser.data_models.get_multi_value_offsets` | دالة |
| `مسج_بارسير_بيانات_موديلس_جلب_وقت` | `msg_parser.data_models.get_time` | دالة |
| `مسج_بارسير_كلي_إنشاء_بارسير` | `msg_parser.cli.create_parser` | دالة |
| `مسج_بارسير_كلي_فول_باثس` | `msg_parser.cli.FullPaths` | دالة |
| `مسج_بارسير_كلي_مين` | `msg_parser.cli.main` | دالة |
| `مسج_بارسير_كلي_هل_دير` | `msg_parser.cli.is_dir` | دالة |
| `مسج_بارسير_مسج_بارسير_اتاتشمينت` | `msg_parser.msg_parser.Attachment` | دالة |
| `مسج_بارسير_مسج_بارسير_بارس_يميل_هيديرس` | `msg_parser.msg_parser.parse_email_headers` | دالة |
| `مسج_بارسير_مسج_بارسير_ريسيبينت` | `msg_parser.msg_parser.Recipient` | دالة |
| `مسج_بارسير_مسج_بارسير_فورمات_حجم` | `msg_parser.msg_parser.format_size` | دالة |
| `مسج_بارسير_مسج_بارسير_مس_وكس_ميساج` | `msg_parser.msg_parser.MsOxMessage` | دالة |
| `مسج_بارسير_مسج_بارسير_مس_وكس_ميساج_جلب_بروبيرتيس` | `msg_parser.msg_parser.MsOxMessage.get_properties` | دالة |
| `مسج_بارسير_مسج_بارسير_مس_وكس_ميساج_جلب_بروبيرتيس_اس_قاموس` | `msg_parser.msg_parser.MsOxMessage.get_properties_as_dict` | دالة |
| `مسج_بارسير_مسج_بارسير_مس_وكس_ميساج_جلب_ميساج_اس_جسون` | `msg_parser.msg_parser.MsOxMessage.get_message_as_json` | دالة |
| `مسج_بارسير_مسج_بارسير_مس_وكس_ميساج_جلب_يميل_ميم_كونتينت` | `msg_parser.msg_parser.MsOxMessage.get_email_mime_content` | دالة |
| `مسج_بارسير_مسج_بارسير_مس_وكس_ميساج_ساف_يميل_ملف` | `msg_parser.msg_parser.MsOxMessage.save_email_file` | دالة |
| `مسج_بارسير_مسج_بارسير_مس_وكس_ميساج_هل_فاليد_مسج_ملف` | `msg_parser.msg_parser.MsOxMessage.is_valid_msg_file` | دالة |
| `مسج_بارسير_مسج_بارسير_ميساج` | `msg_parser.msg_parser.Message` | دالة |
| `مسج_بارسير_مسج_بارسير_ميساج_اس_قاموس` | `msg_parser.msg_parser.Message.as_dict` | دالة |
| `مسج_بارسير_يميل_بويلدير_سطّح_قائمة` | `msg_parser.email_builder.flatten_list` | دالة |
| `مسج_بارسير_يميل_بويلدير_نورماليز` | `msg_parser.email_builder.normalize` | دالة |
| `مسج_بارسير_يميل_بويلدير_يميل_فورماتير` | `msg_parser.email_builder.EmailFormatter` | دالة |
| `مسج_بارسير_يميل_بويلدير_يميل_فورماتير_بويلد_يميل` | `msg_parser.email_builder.EmailFormatter.build_email` | دالة |
| `مسج_بارسير_يميل_بويلدير_يميل_فورماتير_ساف_ملف` | `msg_parser.email_builder.EmailFormatter.save_file` | دالة |
| `مسج_بارسير_مسج_بارسير_TOP_LEVEL_هيدير_SIZE` | `msg_parser.msg_parser.TOP_LEVEL_HEADER_SIZE` | ثابت |
| `مسج_بارسير_مسج_بارسير_اتاتشمينت_هيدير_SIZE` | `msg_parser.msg_parser.ATTACHMENT_HEADER_SIZE` | ثابت |
| `مسج_بارسير_مسج_بارسير_ريسيبينت_هيدير_SIZE` | `msg_parser.msg_parser.RECIPIENT_HEADER_SIZE` | ثابت |
| `مسج_بارسير_مسج_بارسير_يمبيديد_MSG_هيدير_SIZE` | `msg_parser.msg_parser.EMBEDDED_MSG_HEADER_SIZE` | ثابت |
