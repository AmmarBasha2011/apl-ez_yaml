"""مولّد تلقائياً — مكتبة ez_yaml لـ APL.

مكتبة ez_yaml للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ez_yaml، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

EZ_YAML_FUNCS = {
    "يز_يامل_إلى_ملف": "ez_yaml.to_file",
    "يز_يامل_إلى_نص": "ez_yaml.to_string",
    "يز_يامل_إلى_وبجيكت": "ez_yaml.to_object",
    "يز_يامل_جلب_يامل": "ez_yaml.get_yaml",
    "يز_يامل_ميرج_فيليس_إلى_وبجيكت": "ez_yaml.merge_files_to_object",
    "يز_يامل_يفال_حمّل_يامل_ملف_تاج": "ez_yaml.eval_load_yaml_file_tag",
}

EZ_YAML_CONSTS = {
}

IMPORT_MODULES = ['ez_yaml']
IMPORT_CHECK = r"(?<![\w.])(?:ez_yaml)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

EZ_YAML_HELP = [
    "# ez_yaml - مكتبة ez_yaml للغة APL",
]

_EZ_YAML_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ez_yaml_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in EZ_YAML_CONSTS:
        return EZ_YAML_CONSTS[word]
    if word in EZ_YAML_FUNCS:
        return EZ_YAML_FUNCS[word] + (open_paren or "")
    return match.group(0)


def EZ_YAML_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _EZ_YAML_TOKEN.sub(_ez_yaml_replace, text)
