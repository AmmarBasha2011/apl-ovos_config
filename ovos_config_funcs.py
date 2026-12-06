"""مولّد تلقائياً — مكتبة ovos_config لـ APL.

مكتبة ovos_config للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ovos_config، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

OVOS_CONFIG_FUNCS = {
    "وفوس_إعداد_إعداد_اقرأ_ميكروفت_إعداد": "ovos_config.config.read_mycroft_config",
    "وفوس_إعداد_إعداد_حدّث_ميكروفت_إعداد": "ovos_config.config.update_mycroft_config",
    "وفوس_إعداد_إعداد_كونفيجوراتيون": "ovos_config.config.Configuration",
    "وفوس_إعداد_إعداد_كونفيجوراتيون_اسحب": "ovos_config.config.Configuration.pop",
    "وفوس_إعداد_إعداد_كونفيجوراتيون_امسح_ذاكرة_مؤقتة": "ovos_config.config.Configuration.clear_cache",
    "وفوس_إعداد_إعداد_كونفيجوراتيون_باتش": "ovos_config.config.Configuration.patch",
    "وفوس_إعداد_إعداد_كونفيجوراتيون_باتش_امسح": "ovos_config.config.Configuration.patch_clear",
    "وفوس_إعداد_إعداد_كونفيجوراتيون_جلب_سيستيم_كونسترينتس": "ovos_config.config.Configuration.get_system_constraints",
    "وفوس_إعداد_إعداد_كونفيجوراتيون_حدّث": "ovos_config.config.Configuration.update",
    "وفوس_إعداد_إعداد_كونفيجوراتيون_حمّل_إعداد_ستاك": "ovos_config.config.Configuration.load_config_stack",
    "وفوس_إعداد_إعداد_كونفيجوراتيون_حمّل_كل_كونفيجس": "ovos_config.config.Configuration.load_all_configs",
    "وفوس_إعداد_إعداد_كونفيجوراتيون_ديريجيستير_بوس": "ovos_config.config.Configuration.deregister_bus",
    "وفوس_إعداد_إعداد_كونفيجوراتيون_ريسيت": "ovos_config.config.Configuration.reset",
    "وفوس_إعداد_إعداد_كونفيجوراتيون_ريلود": "ovos_config.config.Configuration.reload",
    "وفوس_إعداد_إعداد_كونفيجوراتيون_صفّي_اند_ميرج": "ovos_config.config.Configuration.filter_and_merge",
    "وفوس_إعداد_إعداد_كونفيجوراتيون_ضبط_إعداد_حدّث_هاندليرس": "ovos_config.config.Configuration.set_config_update_handlers",
    "وفوس_إعداد_إعداد_كونفيجوراتيون_ضبط_إعداد_واتشير": "ovos_config.config.Configuration.set_config_watcher",
    "وفوس_إعداد_إعداد_كونفيجوراتيون_عناصر": "ovos_config.config.Configuration.items",
    "وفوس_إعداد_إعداد_كونفيجوراتيون_قيم": "ovos_config.config.Configuration.values",
    "وفوس_إعداد_إعداد_كونفيجوراتيون_مفاتيح": "ovos_config.config.Configuration.keys",
    "وفوس_إعداد_إعداد_كونفيجوراتيون_هاندل_ريموت_حدّث": "ovos_config.config.Configuration.handle_remote_update",
    "وفوس_إعداد_إعداد_كونفيجوراتيون_وبداتيد": "ovos_config.config.Configuration.updated",
    "وفوس_إعداد_لغة_جلب_إعداد_تز": "ovos_config.locale.get_config_tz",
    "وفوس_إعداد_لغة_جلب_افتراضي_تز": "ovos_config.locale.get_default_tz",
    "وفوس_إعداد_لغة_جلب_افتراضي_لانج": "ovos_config.locale.get_default_lang",
    "وفوس_إعداد_لغة_جلب_بريماري_لانج_كود": "ovos_config.locale.get_primary_lang_code",
    "وفوس_إعداد_لغة_جلب_فاليد_لانجواجيس": "ovos_config.locale.get_valid_languages",
    "وفوس_إعداد_لغة_جلب_فول_لانج_كود": "ovos_config.locale.get_full_lang_code",
    "وفوس_إعداد_لغة_حمّل_لانجواج": "ovos_config.locale.load_language",
    "وفوس_إعداد_لغة_حمّل_لانجواجيس": "ovos_config.locale.load_languages",
    "وفوس_إعداد_لغة_سيتوب_لغة": "ovos_config.locale.setup_locale",
    "وفوس_إعداد_لغة_ضبط_افتراضي_تز": "ovos_config.locale.set_default_tz",
    "وفوس_إعداد_لغة_ضبط_افتراضي_لانج": "ovos_config.locale.set_default_lang",
    "وفوس_إعداد_لغة_ضبط_افتراضي_لف_لانج": "ovos_config.locale.set_default_lf_lang",
    "وفوس_إعداد_لوكاتيونس_جد_افتراضي_إعداد": "ovos_config.locations.find_default_config",
    "وفوس_إعداد_لوكاتيونس_جد_وسير_إعداد": "ovos_config.locations.find_user_config",
    "وفوس_إعداد_لوكاتيونس_جلب_إعداد_لوكاتيونس": "ovos_config.locations.get_config_locations",
    "وفوس_إعداد_لوكاتيونس_جلب_كسدج_إعداد_ديرس": "ovos_config.locations.get_xdg_config_dirs",
    "وفوس_إعداد_لوكاتيونس_جلب_كسدج_إعداد_ساف_مسار": "ovos_config.locations.get_xdg_config_save_path",
    "وفوس_إعداد_لوكاتيونس_جلب_كسدج_إعداد_لوكاتيونس": "ovos_config.locations.get_xdg_config_locations",
    "وفوس_إعداد_لوكاتيونس_جلب_كسدج_بيانات_ديرس": "ovos_config.locations.get_xdg_data_dirs",
    "وفوس_إعداد_لوكاتيونس_جلب_كسدج_بيانات_ساف_مسار": "ovos_config.locations.get_xdg_data_save_path",
    "وفوس_إعداد_لوكاتيونس_جلب_كسدج_ذاكرة_مؤقتة_ساف_مسار": "ovos_config.locations.get_xdg_cache_save_path",
    "وفوس_إعداد_لوكاتيونس_جلب_ويبكاتش_لوكاتيون": "ovos_config.locations.get_webcache_location",
    "وفوس_إعداد_موديلس_اقرأ_فقط_إعداد": "ovos_config.models.ReadOnlyConfig",
    "وفوس_إعداد_موديلس_اقرأ_فقط_إعداد_ريلود": "ovos_config.models.ReadOnlyConfig.reload",
    "وفوس_إعداد_موديلس_اقرأ_فقط_إعداد_ستور": "ovos_config.models.ReadOnlyConfig.store",
    "وفوس_إعداد_موديلس_اقرأ_فقط_إعداد_ميرج": "ovos_config.models.ReadOnlyConfig.merge",
    "وفوس_إعداد_موديلس_ريموت_كونف": "ovos_config.models.RemoteConf",
    "وفوس_إعداد_موديلس_لوكال_كونف": "ovos_config.models.LocalConf",
    "وفوس_إعداد_موديلس_لوكال_كونف_حمّل_لوكال": "ovos_config.models.LocalConf.load_local",
    "وفوس_إعداد_موديلس_لوكال_كونف_ريلود": "ovos_config.models.LocalConf.reload",
    "وفوس_إعداد_موديلس_لوكال_كونف_ستور": "ovos_config.models.LocalConf.store",
    "وفوس_إعداد_موديلس_لوكال_كونف_ميرج": "ovos_config.models.LocalConf.merge",
    "وفوس_إعداد_موديلس_ميكروفت_افتراضي_إعداد": "ovos_config.models.MycroftDefaultConfig",
    "وفوس_إعداد_موديلس_ميكروفت_افتراضي_إعداد_ضبط_روت_إعداد_مسار": "ovos_config.models.MycroftDefaultConfig.set_root_config_path",
    "وفوس_إعداد_موديلس_ميكروفت_سيستيم_إعداد": "ovos_config.models.MycroftSystemConfig",
    "وفوس_إعداد_موديلس_ميكروفت_وسير_إعداد": "ovos_config.models.MycroftUserConfig",
    "وفوس_إعداد_موديلس_وفوس_ديستريبوتيون_إعداد": "ovos_config.models.OvosDistributionConfig",
    "وفوس_إعداد_ميتا_جلب_إعداد_فيلينام": "ovos_config.meta.get_config_filename",
    "وفوس_إعداد_ميتا_جلب_كسدج_أساس": "ovos_config.meta.get_xdg_base",
    "وفوس_إعداد_ميتا_جلب_وفوس_إعداد": "ovos_config.meta.get_ovos_config",
    "وفوس_إعداد_ميتا_جلب_وفوس_افتراضي_إعداد_باثس": "ovos_config.meta.get_ovos_default_config_paths",
    "وفوس_إعداد_ميتا_ساف_وفوس_إعداد": "ovos_config.meta.save_ovos_config",
    "وفوس_إعداد_ميتا_ضبط_إعداد_فيلينام": "ovos_config.meta.set_config_filename",
    "وفوس_إعداد_ميتا_ضبط_افتراضي_إعداد": "ovos_config.meta.set_default_config",
    "وفوس_إعداد_ميتا_ضبط_كسدج_أساس": "ovos_config.meta.set_xdg_base",
    "وفوس_إعداد_ميتا_هل_وسينج_كسدج": "ovos_config.meta.is_using_xdg",
    "وفوس_إعداد_وتيلس_ملف_واتشير": "ovos_config.utils.FileWatcher",
    "وفوس_إعداد_وتيلس_ملف_يفينت_هاندلير": "ovos_config.utils.FileEventHandler",
    "وفوس_إعداد_وتيلس_ينيت_مودول_إعداد": "ovos_config.utils.init_module_config",
}

OVOS_CONFIG_CONSTS = {
    "وفوس_إعداد_USER_إعداد": "ovos_config.USER_CONFIG",
    "وفوس_إعداد_إعداد_OLD_USER_إعداد": "ovos_config.config.OLD_USER_CONFIG",
    "وفوس_إعداد_افتراضي_إعداد": "ovos_config.DEFAULT_CONFIG",
    "وفوس_إعداد_سيستيم_إعداد": "ovos_config.SYSTEM_CONFIG",
    "وفوس_إعداد_فيرسيون_فيرسيون_ALPHA": "ovos_config.version.VERSION_ALPHA",
    "وفوس_إعداد_فيرسيون_فيرسيون_BUILD": "ovos_config.version.VERSION_BUILD",
    "وفوس_إعداد_فيرسيون_فيرسيون_MAJOR": "ovos_config.version.VERSION_MAJOR",
    "وفوس_إعداد_فيرسيون_فيرسيون_MINOR": "ovos_config.version.VERSION_MINOR",
    "وفوس_إعداد_لوكاتيونس_OLD_USER_إعداد": "ovos_config.locations.OLD_USER_CONFIG",
    "وفوس_إعداد_لوكاتيونس_USER_إعداد": "ovos_config.locations.USER_CONFIG",
    "وفوس_إعداد_لوكاتيونس_WEB_إعداد_CACHE": "ovos_config.locations.WEB_CONFIG_CACHE",
    "وفوس_إعداد_لوكاتيونس_افتراضي_إعداد": "ovos_config.locations.DEFAULT_CONFIG",
    "وفوس_إعداد_لوكاتيونس_ديستريبوتيون_إعداد": "ovos_config.locations.DISTRIBUTION_CONFIG",
    "وفوس_إعداد_لوكاتيونس_ريموت_إعداد": "ovos_config.locations.REMOTE_CONFIG",
    "وفوس_إعداد_لوكاتيونس_سيستيم_إعداد": "ovos_config.locations.SYSTEM_CONFIG",
    "وفوس_إعداد_موديلس_USER_إعداد": "ovos_config.models.USER_CONFIG",
    "وفوس_إعداد_موديلس_WEB_إعداد_CACHE": "ovos_config.models.WEB_CONFIG_CACHE",
    "وفوس_إعداد_موديلس_افتراضي_إعداد": "ovos_config.models.DEFAULT_CONFIG",
    "وفوس_إعداد_موديلس_ديستريبوتيون_إعداد": "ovos_config.models.DISTRIBUTION_CONFIG",
    "وفوس_إعداد_موديلس_سيستيم_إعداد": "ovos_config.models.SYSTEM_CONFIG",
}

IMPORT_MODULES = ['ovos_config', 'ovos_config.config', 'ovos_config.locale', 'ovos_config.locations', 'ovos_config.meta', 'ovos_config.models', 'ovos_config.utils', 'ovos_config.version']
IMPORT_CHECK = r"(?<![\w.])(?:ovos_config)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

OVOS_CONFIG_HELP = [
    "# ovos_config - مكتبة ovos_config للغة APL",
]

_OVOS_CONFIG_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ovos_config_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in OVOS_CONFIG_CONSTS:
        return OVOS_CONFIG_CONSTS[word]
    if word in OVOS_CONFIG_FUNCS:
        return OVOS_CONFIG_FUNCS[word] + (open_paren or "")
    return match.group(0)


def OVOS_CONFIG_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _OVOS_CONFIG_TOKEN.sub(_ovos_config_replace, text)
