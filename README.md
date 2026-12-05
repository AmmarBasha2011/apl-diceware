# مكتبة diceware للغة APL

مكتبة diceware للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `diceware`.

## التثبيت

```
عمار مكتبة تحميل diceware
```

أو من داخل مشروعك:

```apl
استورد diceware
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `diceware`، فلازم تكون متسطبة:

```
pip install diceware
```

## الكلمات اللي بتضيفها

**29 عنصراً عربياً** (الدوال: 25، الثوابت: 4).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ديسيوار_أدرج_سبيسيال_حرف` | `diceware.insert_special_char` | دالة |
| `ديسيوار_إعداد_جلب_إعداد_قاموس` | `diceware.config.get_config_dict` | دالة |
| `ديسيوار_إعداد_جلب_كونفيجبارسير` | `diceware.config.get_configparser` | دالة |
| `ديسيوار_إعداد_فاليد_لوكاتيونس` | `diceware.config.valid_locations` | دالة |
| `ديسيوار_إعداد_نص_إلى_وليست_قائمة` | `diceware.config.string_to_wlist_list` | دالة |
| `ديسيوار_برينت_فيرسيون` | `diceware.print_version` | دالة |
| `ديسيوار_برينت_وردليست_ديرس` | `diceware.print_wordlist_dirs` | دالة |
| `ديسيوار_جلب_باسفراس` | `diceware.get_passphrase` | دالة |
| `ديسيوار_جلب_عشوائي_ساورسيس` | `diceware.get_random_sources` | دالة |
| `ديسيوار_عشوائي_ساورسيس_ريل_ديك_عشوائي_ساورك` | `diceware.random_sources.RealDiceRandomSource` | دالة |
| `ديسيوار_عشوائي_ساورسيس_ريل_ديك_عشوائي_ساورك_بر_تشيك` | `diceware.random_sources.RealDiceRandomSource.pre_check` | دالة |
| `ديسيوار_عشوائي_ساورسيس_ريل_ديك_عشوائي_ساورك_تشويك` | `diceware.random_sources.RealDiceRandomSource.choice` | دالة |
| `ديسيوار_عشوائي_ساورسيس_ريل_ديك_عشوائي_ساورك_جلب_نوم_رولس` | `diceware.random_sources.RealDiceRandomSource.get_num_rolls` | دالة |
| `ديسيوار_عشوائي_ساورسيس_سيستيم_عشوائي_ساورك` | `diceware.random_sources.SystemRandomSource` | دالة |
| `ديسيوار_عشوائي_ساورسيس_سيستيم_عشوائي_ساورك_تشويك` | `diceware.random_sources.SystemRandomSource.choice` | دالة |
| `ديسيوار_لوجير_كونفيجور` | `diceware.logger.configure` | دالة |
| `ديسيوار_مين` | `diceware.main` | دالة |
| `ديسيوار_هاندل_خيارات` | `diceware.handle_options` | دالة |
| `ديسيوار_وردليست_جلب_وردليست_ديرس` | `diceware.wordlist.get_wordlist_dirs` | دالة |
| `ديسيوار_وردليست_جلب_وردليست_مسار` | `diceware.wordlist.get_wordlist_path` | دالة |
| `ديسيوار_وردليست_جلب_وردليست_ناميس` | `diceware.wordlist.get_wordlist_names` | دالة |
| `ديسيوار_وردليست_جلب_وردليستس_دير` | `diceware.wordlist.get_wordlists_dir` | دالة |
| `ديسيوار_وردليست_كلمة_قائمة` | `diceware.wordlist.WordList` | دالة |
| `ديسيوار_وردليست_كلمة_قائمة_ريفين_ينتري` | `diceware.wordlist.WordList.refine_entry` | دالة |
| `ديسيوار_وردليست_كلمة_قائمة_هل_سيجنيد` | `diceware.wordlist.WordList.is_signed` | دالة |
| `ديسيوار_GPL_TEXT` | `diceware.GPL_TEXT` | ثابت |
| `ديسيوار_سبيسيال_CHARS` | `diceware.SPECIAL_CHARS` | ثابت |
| `ديسيوار_وردليست_MAX_IN_MEM_SIZE` | `diceware.wordlist.MAX_IN_MEM_SIZE` | ثابت |
| `ديسيوار_ينوينت` | `diceware.ENOENT` | ثابت |
