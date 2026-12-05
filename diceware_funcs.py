"""مولّد تلقائياً — مكتبة diceware لـ APL.

مكتبة diceware للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية diceware، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DICEWARE_FUNCS = {
    "ديسيوار_أدرج_سبيسيال_حرف": "diceware.insert_special_char",
    "ديسيوار_إعداد_جلب_إعداد_قاموس": "diceware.config.get_config_dict",
    "ديسيوار_إعداد_جلب_كونفيجبارسير": "diceware.config.get_configparser",
    "ديسيوار_إعداد_فاليد_لوكاتيونس": "diceware.config.valid_locations",
    "ديسيوار_إعداد_نص_إلى_وليست_قائمة": "diceware.config.string_to_wlist_list",
    "ديسيوار_برينت_فيرسيون": "diceware.print_version",
    "ديسيوار_برينت_وردليست_ديرس": "diceware.print_wordlist_dirs",
    "ديسيوار_جلب_باسفراس": "diceware.get_passphrase",
    "ديسيوار_جلب_عشوائي_ساورسيس": "diceware.get_random_sources",
    "ديسيوار_عشوائي_ساورسيس_ريل_ديك_عشوائي_ساورك": "diceware.random_sources.RealDiceRandomSource",
    "ديسيوار_عشوائي_ساورسيس_ريل_ديك_عشوائي_ساورك_بر_تشيك": "diceware.random_sources.RealDiceRandomSource.pre_check",
    "ديسيوار_عشوائي_ساورسيس_ريل_ديك_عشوائي_ساورك_تشويك": "diceware.random_sources.RealDiceRandomSource.choice",
    "ديسيوار_عشوائي_ساورسيس_ريل_ديك_عشوائي_ساورك_جلب_نوم_رولس": "diceware.random_sources.RealDiceRandomSource.get_num_rolls",
    "ديسيوار_عشوائي_ساورسيس_سيستيم_عشوائي_ساورك": "diceware.random_sources.SystemRandomSource",
    "ديسيوار_عشوائي_ساورسيس_سيستيم_عشوائي_ساورك_تشويك": "diceware.random_sources.SystemRandomSource.choice",
    "ديسيوار_لوجير_كونفيجور": "diceware.logger.configure",
    "ديسيوار_مين": "diceware.main",
    "ديسيوار_هاندل_خيارات": "diceware.handle_options",
    "ديسيوار_وردليست_جلب_وردليست_ديرس": "diceware.wordlist.get_wordlist_dirs",
    "ديسيوار_وردليست_جلب_وردليست_مسار": "diceware.wordlist.get_wordlist_path",
    "ديسيوار_وردليست_جلب_وردليست_ناميس": "diceware.wordlist.get_wordlist_names",
    "ديسيوار_وردليست_جلب_وردليستس_دير": "diceware.wordlist.get_wordlists_dir",
    "ديسيوار_وردليست_كلمة_قائمة": "diceware.wordlist.WordList",
    "ديسيوار_وردليست_كلمة_قائمة_ريفين_ينتري": "diceware.wordlist.WordList.refine_entry",
    "ديسيوار_وردليست_كلمة_قائمة_هل_سيجنيد": "diceware.wordlist.WordList.is_signed",
}

DICEWARE_CONSTS = {
    "ديسيوار_GPL_TEXT": "diceware.GPL_TEXT",
    "ديسيوار_سبيسيال_CHARS": "diceware.SPECIAL_CHARS",
    "ديسيوار_وردليست_MAX_IN_MEM_SIZE": "diceware.wordlist.MAX_IN_MEM_SIZE",
    "ديسيوار_ينوينت": "diceware.ENOENT",
}

IMPORT_MODULES = ['diceware', 'diceware.config', 'diceware.logger', 'diceware.random_sources', 'diceware.wordlist']
IMPORT_CHECK = r"(?<![\w.])(?:diceware)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DICEWARE_HELP = [
    "# diceware - مكتبة diceware للغة APL",
]

_DICEWARE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _diceware_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DICEWARE_CONSTS:
        return DICEWARE_CONSTS[word]
    if word in DICEWARE_FUNCS:
        return DICEWARE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DICEWARE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DICEWARE_TOKEN.sub(_diceware_replace, text)
