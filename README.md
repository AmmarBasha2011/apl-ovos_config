# مكتبة ovos_config للغة APL

مكتبة ovos_config للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `ovos_config`.

## التثبيت

```
عمار مكتبة تحميل ovos_config
```

أو من داخل مشروعك:

```apl
استورد ovos_config
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `ovos_config`، فلازم تكون متسطبة:

```
pip install ovos-config
```

## الكلمات اللي بتضيفها

**91 عنصراً عربياً** (الدوال: 71، الثوابت: 20).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `وفوس_إعداد_إعداد_اقرأ_ميكروفت_إعداد` | `ovos_config.config.read_mycroft_config` | دالة |
| `وفوس_إعداد_إعداد_حدّث_ميكروفت_إعداد` | `ovos_config.config.update_mycroft_config` | دالة |
| `وفوس_إعداد_إعداد_كونفيجوراتيون` | `ovos_config.config.Configuration` | دالة |
| `وفوس_إعداد_إعداد_كونفيجوراتيون_اسحب` | `ovos_config.config.Configuration.pop` | دالة |
| `وفوس_إعداد_إعداد_كونفيجوراتيون_امسح_ذاكرة_مؤقتة` | `ovos_config.config.Configuration.clear_cache` | دالة |
| `وفوس_إعداد_إعداد_كونفيجوراتيون_باتش` | `ovos_config.config.Configuration.patch` | دالة |
| `وفوس_إعداد_إعداد_كونفيجوراتيون_باتش_امسح` | `ovos_config.config.Configuration.patch_clear` | دالة |
| `وفوس_إعداد_إعداد_كونفيجوراتيون_جلب_سيستيم_كونسترينتس` | `ovos_config.config.Configuration.get_system_constraints` | دالة |
| `وفوس_إعداد_إعداد_كونفيجوراتيون_حدّث` | `ovos_config.config.Configuration.update` | دالة |
| `وفوس_إعداد_إعداد_كونفيجوراتيون_حمّل_إعداد_ستاك` | `ovos_config.config.Configuration.load_config_stack` | دالة |
| `وفوس_إعداد_إعداد_كونفيجوراتيون_حمّل_كل_كونفيجس` | `ovos_config.config.Configuration.load_all_configs` | دالة |
| `وفوس_إعداد_إعداد_كونفيجوراتيون_ديريجيستير_بوس` | `ovos_config.config.Configuration.deregister_bus` | دالة |
| `وفوس_إعداد_إعداد_كونفيجوراتيون_ريسيت` | `ovos_config.config.Configuration.reset` | دالة |
| `وفوس_إعداد_إعداد_كونفيجوراتيون_ريلود` | `ovos_config.config.Configuration.reload` | دالة |
| `وفوس_إعداد_إعداد_كونفيجوراتيون_صفّي_اند_ميرج` | `ovos_config.config.Configuration.filter_and_merge` | دالة |
| `وفوس_إعداد_إعداد_كونفيجوراتيون_ضبط_إعداد_حدّث_هاندليرس` | `ovos_config.config.Configuration.set_config_update_handlers` | دالة |
| `وفوس_إعداد_إعداد_كونفيجوراتيون_ضبط_إعداد_واتشير` | `ovos_config.config.Configuration.set_config_watcher` | دالة |
| `وفوس_إعداد_إعداد_كونفيجوراتيون_عناصر` | `ovos_config.config.Configuration.items` | دالة |
| `وفوس_إعداد_إعداد_كونفيجوراتيون_قيم` | `ovos_config.config.Configuration.values` | دالة |
| `وفوس_إعداد_إعداد_كونفيجوراتيون_مفاتيح` | `ovos_config.config.Configuration.keys` | دالة |
| `وفوس_إعداد_إعداد_كونفيجوراتيون_هاندل_ريموت_حدّث` | `ovos_config.config.Configuration.handle_remote_update` | دالة |
| `وفوس_إعداد_إعداد_كونفيجوراتيون_وبداتيد` | `ovos_config.config.Configuration.updated` | دالة |
| `وفوس_إعداد_لغة_جلب_إعداد_تز` | `ovos_config.locale.get_config_tz` | دالة |
| `وفوس_إعداد_لغة_جلب_افتراضي_تز` | `ovos_config.locale.get_default_tz` | دالة |
| `وفوس_إعداد_لغة_جلب_افتراضي_لانج` | `ovos_config.locale.get_default_lang` | دالة |
| `وفوس_إعداد_لغة_جلب_بريماري_لانج_كود` | `ovos_config.locale.get_primary_lang_code` | دالة |
| `وفوس_إعداد_لغة_جلب_فاليد_لانجواجيس` | `ovos_config.locale.get_valid_languages` | دالة |
| `وفوس_إعداد_لغة_جلب_فول_لانج_كود` | `ovos_config.locale.get_full_lang_code` | دالة |
| `وفوس_إعداد_لغة_حمّل_لانجواج` | `ovos_config.locale.load_language` | دالة |
| `وفوس_إعداد_لغة_حمّل_لانجواجيس` | `ovos_config.locale.load_languages` | دالة |
| `وفوس_إعداد_لغة_سيتوب_لغة` | `ovos_config.locale.setup_locale` | دالة |
| `وفوس_إعداد_لغة_ضبط_افتراضي_تز` | `ovos_config.locale.set_default_tz` | دالة |
| `وفوس_إعداد_لغة_ضبط_افتراضي_لانج` | `ovos_config.locale.set_default_lang` | دالة |
| `وفوس_إعداد_لغة_ضبط_افتراضي_لف_لانج` | `ovos_config.locale.set_default_lf_lang` | دالة |
| `وفوس_إعداد_لوكاتيونس_جد_افتراضي_إعداد` | `ovos_config.locations.find_default_config` | دالة |
| `وفوس_إعداد_لوكاتيونس_جد_وسير_إعداد` | `ovos_config.locations.find_user_config` | دالة |
| `وفوس_إعداد_لوكاتيونس_جلب_إعداد_لوكاتيونس` | `ovos_config.locations.get_config_locations` | دالة |
| `وفوس_إعداد_لوكاتيونس_جلب_كسدج_إعداد_ديرس` | `ovos_config.locations.get_xdg_config_dirs` | دالة |
| `وفوس_إعداد_لوكاتيونس_جلب_كسدج_إعداد_ساف_مسار` | `ovos_config.locations.get_xdg_config_save_path` | دالة |
| `وفوس_إعداد_لوكاتيونس_جلب_كسدج_إعداد_لوكاتيونس` | `ovos_config.locations.get_xdg_config_locations` | دالة |
| `وفوس_إعداد_لوكاتيونس_جلب_كسدج_بيانات_ديرس` | `ovos_config.locations.get_xdg_data_dirs` | دالة |
| `وفوس_إعداد_لوكاتيونس_جلب_كسدج_بيانات_ساف_مسار` | `ovos_config.locations.get_xdg_data_save_path` | دالة |
| `وفوس_إعداد_لوكاتيونس_جلب_كسدج_ذاكرة_مؤقتة_ساف_مسار` | `ovos_config.locations.get_xdg_cache_save_path` | دالة |
| `وفوس_إعداد_لوكاتيونس_جلب_ويبكاتش_لوكاتيون` | `ovos_config.locations.get_webcache_location` | دالة |
| `وفوس_إعداد_موديلس_اقرأ_فقط_إعداد` | `ovos_config.models.ReadOnlyConfig` | دالة |
| `وفوس_إعداد_موديلس_اقرأ_فقط_إعداد_ريلود` | `ovos_config.models.ReadOnlyConfig.reload` | دالة |
| `وفوس_إعداد_موديلس_اقرأ_فقط_إعداد_ستور` | `ovos_config.models.ReadOnlyConfig.store` | دالة |
| `وفوس_إعداد_موديلس_اقرأ_فقط_إعداد_ميرج` | `ovos_config.models.ReadOnlyConfig.merge` | دالة |
| `وفوس_إعداد_موديلس_ريموت_كونف` | `ovos_config.models.RemoteConf` | دالة |
| `وفوس_إعداد_موديلس_لوكال_كونف` | `ovos_config.models.LocalConf` | دالة |
| `وفوس_إعداد_موديلس_لوكال_كونف_حمّل_لوكال` | `ovos_config.models.LocalConf.load_local` | دالة |
| `وفوس_إعداد_موديلس_لوكال_كونف_ريلود` | `ovos_config.models.LocalConf.reload` | دالة |
| `وفوس_إعداد_موديلس_لوكال_كونف_ستور` | `ovos_config.models.LocalConf.store` | دالة |
| `وفوس_إعداد_موديلس_لوكال_كونف_ميرج` | `ovos_config.models.LocalConf.merge` | دالة |
| `وفوس_إعداد_موديلس_ميكروفت_افتراضي_إعداد` | `ovos_config.models.MycroftDefaultConfig` | دالة |
| `وفوس_إعداد_موديلس_ميكروفت_افتراضي_إعداد_ضبط_روت_إعداد_مسار` | `ovos_config.models.MycroftDefaultConfig.set_root_config_path` | دالة |
| `وفوس_إعداد_موديلس_ميكروفت_سيستيم_إعداد` | `ovos_config.models.MycroftSystemConfig` | دالة |
| `وفوس_إعداد_موديلس_ميكروفت_وسير_إعداد` | `ovos_config.models.MycroftUserConfig` | دالة |
| `وفوس_إعداد_موديلس_وفوس_ديستريبوتيون_إعداد` | `ovos_config.models.OvosDistributionConfig` | دالة |
| `وفوس_إعداد_ميتا_جلب_إعداد_فيلينام` | `ovos_config.meta.get_config_filename` | دالة |
| `وفوس_إعداد_ميتا_جلب_كسدج_أساس` | `ovos_config.meta.get_xdg_base` | دالة |
| `وفوس_إعداد_ميتا_جلب_وفوس_إعداد` | `ovos_config.meta.get_ovos_config` | دالة |
| `وفوس_إعداد_ميتا_جلب_وفوس_افتراضي_إعداد_باثس` | `ovos_config.meta.get_ovos_default_config_paths` | دالة |
| `وفوس_إعداد_ميتا_ساف_وفوس_إعداد` | `ovos_config.meta.save_ovos_config` | دالة |
| `وفوس_إعداد_ميتا_ضبط_إعداد_فيلينام` | `ovos_config.meta.set_config_filename` | دالة |
| `وفوس_إعداد_ميتا_ضبط_افتراضي_إعداد` | `ovos_config.meta.set_default_config` | دالة |
| `وفوس_إعداد_ميتا_ضبط_كسدج_أساس` | `ovos_config.meta.set_xdg_base` | دالة |
| `وفوس_إعداد_ميتا_هل_وسينج_كسدج` | `ovos_config.meta.is_using_xdg` | دالة |
| `وفوس_إعداد_وتيلس_ملف_واتشير` | `ovos_config.utils.FileWatcher` | دالة |
| `وفوس_إعداد_وتيلس_ملف_يفينت_هاندلير` | `ovos_config.utils.FileEventHandler` | دالة |
| `وفوس_إعداد_وتيلس_ينيت_مودول_إعداد` | `ovos_config.utils.init_module_config` | دالة |
| `وفوس_إعداد_USER_إعداد` | `ovos_config.USER_CONFIG` | ثابت |
| `وفوس_إعداد_إعداد_OLD_USER_إعداد` | `ovos_config.config.OLD_USER_CONFIG` | ثابت |
| `وفوس_إعداد_افتراضي_إعداد` | `ovos_config.DEFAULT_CONFIG` | ثابت |
| `وفوس_إعداد_سيستيم_إعداد` | `ovos_config.SYSTEM_CONFIG` | ثابت |
| `وفوس_إعداد_فيرسيون_فيرسيون_ALPHA` | `ovos_config.version.VERSION_ALPHA` | ثابت |
| `وفوس_إعداد_فيرسيون_فيرسيون_BUILD` | `ovos_config.version.VERSION_BUILD` | ثابت |
| `وفوس_إعداد_فيرسيون_فيرسيون_MAJOR` | `ovos_config.version.VERSION_MAJOR` | ثابت |
| `وفوس_إعداد_فيرسيون_فيرسيون_MINOR` | `ovos_config.version.VERSION_MINOR` | ثابت |
| `وفوس_إعداد_لوكاتيونس_OLD_USER_إعداد` | `ovos_config.locations.OLD_USER_CONFIG` | ثابت |
| `وفوس_إعداد_لوكاتيونس_USER_إعداد` | `ovos_config.locations.USER_CONFIG` | ثابت |
| `وفوس_إعداد_لوكاتيونس_WEB_إعداد_CACHE` | `ovos_config.locations.WEB_CONFIG_CACHE` | ثابت |
| `وفوس_إعداد_لوكاتيونس_افتراضي_إعداد` | `ovos_config.locations.DEFAULT_CONFIG` | ثابت |
| `وفوس_إعداد_لوكاتيونس_ديستريبوتيون_إعداد` | `ovos_config.locations.DISTRIBUTION_CONFIG` | ثابت |
| `وفوس_إعداد_لوكاتيونس_ريموت_إعداد` | `ovos_config.locations.REMOTE_CONFIG` | ثابت |
| `وفوس_إعداد_لوكاتيونس_سيستيم_إعداد` | `ovos_config.locations.SYSTEM_CONFIG` | ثابت |
| `وفوس_إعداد_موديلس_USER_إعداد` | `ovos_config.models.USER_CONFIG` | ثابت |
| `وفوس_إعداد_موديلس_WEB_إعداد_CACHE` | `ovos_config.models.WEB_CONFIG_CACHE` | ثابت |
| `وفوس_إعداد_موديلس_افتراضي_إعداد` | `ovos_config.models.DEFAULT_CONFIG` | ثابت |
| `وفوس_إعداد_موديلس_ديستريبوتيون_إعداد` | `ovos_config.models.DISTRIBUTION_CONFIG` | ثابت |
| `وفوس_إعداد_موديلس_سيستيم_إعداد` | `ovos_config.models.SYSTEM_CONFIG` | ثابت |
