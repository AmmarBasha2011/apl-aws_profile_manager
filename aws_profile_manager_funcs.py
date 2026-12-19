"""مولّد تلقائياً — مكتبة aws_profile_manager لـ APL.

مكتبة aws_profile_manager للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية aws_profile_manager، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AWS_PROFILE_MANAGER_FUNCS = {
    "أيه_دبليو_إس_بروفايل_بروفيل_أضف_أضف_أضف": "aws_profile_manager.profile_add.add.Add",
    "أيه_دبليو_إس_بروفايل_بروفيل_أضف_أضف_أضف_اسك_اوس_اكسيس_مفتاح_يد": "aws_profile_manager.profile_add.add.Add.ask_aws_access_key_id",
    "أيه_دبليو_إس_بروفايل_بروفيل_أضف_أضف_أضف_اسك_اوس_سيسيون_توكين": "aws_profile_manager.profile_add.add.Add.ask_aws_session_token",
    "أيه_دبليو_إس_بروفايل_بروفيل_أضف_أضف_أضف_اسك_اوس_سيكريت_اكسيس_مفتاح": "aws_profile_manager.profile_add.add.Add.ask_aws_secret_access_key",
    "أيه_دبليو_إس_بروفايل_بروفيل_أضف_أضف_أضف_اسك_بروفيل_اسم": "aws_profile_manager.profile_add.add.Add.ask_profile_name",
    "أيه_دبليو_إس_بروفايل_بروفيل_سويتش_سويتش_سويتش": "aws_profile_manager.profile_switch.switch.Switch",
    "أيه_دبليو_إس_بروفايل_بروفيل_سويتش_سويتش_سويتش_إنشاء_باكوب_فور_افتراضي": "aws_profile_manager.profile_switch.switch.Switch.create_backup_for_default",
    "أيه_دبليو_إس_بروفايل_بروفيل_سويتش_سويتش_سويتش_اسك_جديد_اسم_فور_افتراضي_بروفيل": "aws_profile_manager.profile_switch.switch.Switch.ask_new_name_for_default_profile",
    "أيه_دبليو_إس_بروفايل_بروفيل_سويتش_سويتش_سويتش_جلب_ديفاولتس_باكوب": "aws_profile_manager.profile_switch.switch.Switch.get_defaults_backup",
    "أيه_دبليو_إس_بروفايل_بروفيل_يديت_يديت_يديت": "aws_profile_manager.profile_edit.edit.Edit",
    "أيه_دبليو_إس_بروفايل_بروفيل_يديت_يديت_يديت_اسك_اوس_اكسيس_مفتاح_يد": "aws_profile_manager.profile_edit.edit.Edit.ask_aws_access_key_id",
    "أيه_دبليو_إس_بروفايل_بروفيل_يديت_يديت_يديت_اسك_اوس_سيسيون_توكين": "aws_profile_manager.profile_edit.edit.Edit.ask_aws_session_token",
    "أيه_دبليو_إس_بروفايل_بروفيل_يديت_يديت_يديت_اسك_اوس_سيكريت_اكسيس_مفتاح": "aws_profile_manager.profile_edit.edit.Edit.ask_aws_secret_access_key",
    "أيه_دبليو_إس_بروفايل_دوّر_مفاتيح_دوّر_دوّر": "aws_profile_manager.rotate_keys.rotate.Rotate",
    "أيه_دبليو_إس_بروفايل_دوّر_مفاتيح_دوّر_دوّر_إنشاء_اكسيس_مفتاح": "aws_profile_manager.rotate_keys.rotate.Rotate.create_access_key",
    "أيه_دبليو_إس_بروفايل_دوّر_مفاتيح_دوّر_دوّر_احذف_اكسيس_مفتاح": "aws_profile_manager.rotate_keys.rotate.Rotate.delete_access_key",
    "أيه_دبليو_إس_بروفايل_دوّر_مفاتيح_دوّر_دوّر_جلب_اكسيس_مفاتيح": "aws_profile_manager.rotate_keys.rotate.Rotate.get_access_keys",
    "أيه_دبليو_إس_بروفايل_دوّر_مفاتيح_دوّر_دوّر_جلب_اكسيس_مفتاح_آخر_وسيد": "aws_profile_manager.rotate_keys.rotate.Rotate.get_access_key_last_used",
    "أيه_دبليو_إس_بروفايل_كلي_روت_أعلام": "aws_profile_manager.cli.RootFlags",
    "أيه_دبليو_إس_بروفايل_كلي_سيتوب_تسجيل": "aws_profile_manager.cli.setup_logging",
    "أيه_دبليو_إس_بروفايل_كلي_مي_CLI": "aws_profile_manager.cli.MyCLI",
    "أيه_دبليو_إس_بروفايل_كلي_مي_CLI_جلب_كوماند": "aws_profile_manager.cli.MyCLI.get_command",
    "أيه_دبليو_إس_بروفايل_كلي_مي_CLI_قائمة_كوماندس": "aws_profile_manager.cli.MyCLI.list_commands",
    "أيه_دبليو_إس_بروفايل_كومون_كومون_كومون": "aws_profile_manager.common.common.Common",
    "أيه_دبليو_إس_بروفايل_كومون_كومون_كومون_اوس_اكسيس_مفتاح_يد_فور_سيسيون_توكين_هل_فاليد": "aws_profile_manager.common.common.Common.aws_access_key_id_for_session_token_is_valid",
    "أيه_دبليو_إس_بروفايل_كومون_كومون_كومون_اوس_اكسيس_مفتاح_يد_هل_فاليد": "aws_profile_manager.common.common.Common.aws_access_key_id_is_valid",
    "أيه_دبليو_إس_بروفايل_كومون_كومون_كومون_اوس_سيكريت_اكسيس_مفتاح_هل_فاليد": "aws_profile_manager.common.common.Common.aws_secret_access_key_is_valid",
    "أيه_دبليو_إس_بروفايل_كومون_كومون_كومون_تشوس_بروفيل": "aws_profile_manager.common.common.Common.choose_profile",
    "أيه_دبليو_إس_بروفايل_كومون_كومون_كومون_جلب_كل_بروفيليس": "aws_profile_manager.common.common.Common.get_all_profiles",
    "أيه_دبليو_إس_بروفايل_كومون_كومون_كومون_جلب_وسيرس_هوم": "aws_profile_manager.common.common.Common.get_users_home",
    "أيه_دبليو_إس_بروفايل_كومون_كومون_كومون_جينيرات_جديد_بروفيل_قائمة": "aws_profile_manager.common.common.Common.generate_new_profile_list",
    "أيه_دبليو_إس_بروفايل_كومون_كومون_كومون_ريوريت_كريدينتيالس_ملف": "aws_profile_manager.common.common.Common.rewrite_credentials_file",
}

AWS_PROFILE_MANAGER_CONSTS = {
}

IMPORT_MODULES = ['aws_profile_manager', 'aws_profile_manager.cli', 'aws_profile_manager.common.common', 'aws_profile_manager.profile_add.add', 'aws_profile_manager.profile_edit.edit', 'aws_profile_manager.profile_switch.switch', 'aws_profile_manager.rotate_keys.rotate']
IMPORT_CHECK = r"(?<![\w.])(?:aws_profile_manager)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AWS_PROFILE_MANAGER_HELP = [
    "# aws_profile_manager - مكتبة aws_profile_manager للغة APL",
]

_AWS_PROFILE_MANAGER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _aws_profile_manager_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AWS_PROFILE_MANAGER_CONSTS:
        return AWS_PROFILE_MANAGER_CONSTS[word]
    if word in AWS_PROFILE_MANAGER_FUNCS:
        return AWS_PROFILE_MANAGER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AWS_PROFILE_MANAGER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AWS_PROFILE_MANAGER_TOKEN.sub(_aws_profile_manager_replace, text)
