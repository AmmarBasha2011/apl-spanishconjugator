"""مولّد تلقائياً — مكتبة spanishconjugator لـ APL.

مكتبة spanishconjugator للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية spanishconjugator، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SPANISHCONJUGATOR_FUNCS = {
    "سبانيشكونجوجاتور_تينسيس_سوبجونكتيف_بريسينت_بيرفيكت_سوبجونكتيف_بريسينت_بيرفيكت": "spanishconjugator.tenses.subjunctive.present_perfect.subjunctive_present_perfect",
    "سبانيشكونجوجاتور_تينسيس_سوبجونكتيف_بريسينت_سوبجونكتيف_بريسينت": "spanishconjugator.tenses.subjunctive.present.subjunctive_present",
    "سبانيشكونجوجاتور_تينسيس_سوبجونكتيف_بلوبيرفيكت_سوبجونكتيف_بلوبيرفيكت": "spanishconjugator.tenses.subjunctive.pluperfect.subjunctive_pluperfect",
    "سبانيشكونجوجاتور_تينسيس_سوبجونكتيف_فوتور_بيرفيكت_سوبجونكتيف_فوتور_بيرفيكت": "spanishconjugator.tenses.subjunctive.future_perfect.subjunctive_future_perfect",
    "سبانيشكونجوجاتور_تينسيس_سوبجونكتيف_فوتور_سوبجونكتيف_فوتور": "spanishconjugator.tenses.subjunctive.future.subjunctive_future",
    "سبانيشكونجوجاتور_تينسيس_سوبجونكتيف_يمبيرفيكت_سوبجونكتيف_يمبيرفيكت": "spanishconjugator.tenses.subjunctive.imperfect.subjunctive_imperfect",
    "سبانيشكونجوجاتور_تينسيس_سوبجونكتيف_يمبيرفيكت_سي_سوبجونكتيف_يمبيرفيكت_سي": "spanishconjugator.tenses.subjunctive.imperfect_se.subjunctive_imperfect_se",
    "سبانيشكونجوجاتور_تينسيس_كونديتيونال_بيرفيكت_كونديتيونال_بيرفيكت": "spanishconjugator.tenses.conditional.perfect.conditional_perfect",
    "سبانيشكونجوجاتور_تينسيس_كونديتيونال_بيرفيكت_كونديتيونال_بيرفيكت_أول_بيرسون_بلورال": "spanishconjugator.tenses.conditional.perfect.conditional_perfect_first_person_plural",
    "سبانيشكونجوجاتور_تينسيس_كونديتيونال_بيرفيكت_كونديتيونال_بيرفيكت_أول_بيرسون_سينجولار": "spanishconjugator.tenses.conditional.perfect.conditional_perfect_first_person_singular",
    "سبانيشكونجوجاتور_تينسيس_كونديتيونال_بيرفيكت_كونديتيونال_بيرفيكت_ثانية_بيرسون_بلورال": "spanishconjugator.tenses.conditional.perfect.conditional_perfect_second_person_plural",
    "سبانيشكونجوجاتور_تينسيس_كونديتيونال_بيرفيكت_كونديتيونال_بيرفيكت_ثانية_بيرسون_سينجولار": "spanishconjugator.tenses.conditional.perfect.conditional_perfect_second_person_singular",
    "سبانيشكونجوجاتور_تينسيس_كونديتيونال_بيرفيكت_كونديتيونال_بيرفيكت_ثيرد_بيرسون_بلورال": "spanishconjugator.tenses.conditional.perfect.conditional_perfect_third_person_plural",
    "سبانيشكونجوجاتور_تينسيس_كونديتيونال_بيرفيكت_كونديتيونال_بيرفيكت_ثيرد_بيرسون_سينجولار": "spanishconjugator.tenses.conditional.perfect.conditional_perfect_third_person_singular",
    "سبانيشكونجوجاتور_تينسيس_كونديتيونال_سيمبل_كونديتيونال_كونديتيونال_سيمبل_كونديتيونال": "spanishconjugator.tenses.conditional.simple_conditional.conditional_simple_conditional",
    "سبانيشكونجوجاتور_تينسيس_كونديتيونال_سيمبل_كونديتيونال_كونديتيونال_سيمبل_كونديتيونال_أول_بيرسون_بلورال": "spanishconjugator.tenses.conditional.simple_conditional.conditional_simple_conditional_first_person_plural",
    "سبانيشكونجوجاتور_تينسيس_كونديتيونال_سيمبل_كونديتيونال_كونديتيونال_سيمبل_كونديتيونال_أول_بيرسون_سينجولار": "spanishconjugator.tenses.conditional.simple_conditional.conditional_simple_conditional_first_person_singular",
    "سبانيشكونجوجاتور_تينسيس_كونديتيونال_سيمبل_كونديتيونال_كونديتيونال_سيمبل_كونديتيونال_ثانية_بيرسون_بلورال": "spanishconjugator.tenses.conditional.simple_conditional.conditional_simple_conditional_second_person_plural",
    "سبانيشكونجوجاتور_تينسيس_كونديتيونال_سيمبل_كونديتيونال_كونديتيونال_سيمبل_كونديتيونال_ثانية_بيرسون_سينجولار": "spanishconjugator.tenses.conditional.simple_conditional.conditional_simple_conditional_second_person_singular",
    "سبانيشكونجوجاتور_تينسيس_كونديتيونال_سيمبل_كونديتيونال_كونديتيونال_سيمبل_كونديتيونال_ثيرد_بيرسون_بلورال": "spanishconjugator.tenses.conditional.simple_conditional.conditional_simple_conditional_third_person_plural",
    "سبانيشكونجوجاتور_تينسيس_كونديتيونال_سيمبل_كونديتيونال_كونديتيونال_سيمبل_كونديتيونال_ثيرد_بيرسون_سينجولار": "spanishconjugator.tenses.conditional.simple_conditional.conditional_simple_conditional_third_person_singular",
    "سبانيشكونجوجاتور_تينسيس_يمبيراتيف_افيرماتيف_افيرماتيف": "spanishconjugator.tenses.imperative.affirmative.affirmative",
    "سبانيشكونجوجاتور_تينسيس_يمبيراتيف_نيجاتيف_نيجاتيف": "spanishconjugator.tenses.imperative.negative.negative",
    "سبانيشكونجوجاتور_تينسيس_ينديكاتيف_باست_انتيريور_ينديكاتيف_باست_انتيريور": "spanishconjugator.tenses.indicative.past_anterior.indicative_past_anterior",
    "سبانيشكونجوجاتور_تينسيس_ينديكاتيف_باست_بيرفيكت_ينديكاتيف_باست_بيرفيكت": "spanishconjugator.tenses.indicative.past_perfect.indicative_past_perfect",
    "سبانيشكونجوجاتور_تينسيس_ينديكاتيف_باست_بيرفيكت_ينديكاتيف_باست_بيرفيكت_أول_بيرسون_بلورال": "spanishconjugator.tenses.indicative.past_perfect.indicative_past_perfect_first_person_plural",
    "سبانيشكونجوجاتور_تينسيس_ينديكاتيف_باست_بيرفيكت_ينديكاتيف_باست_بيرفيكت_أول_بيرسون_سينجولار": "spanishconjugator.tenses.indicative.past_perfect.indicative_past_perfect_first_person_singular",
    "سبانيشكونجوجاتور_تينسيس_ينديكاتيف_باست_بيرفيكت_ينديكاتيف_باست_بيرفيكت_ثانية_بيرسون_بلورال": "spanishconjugator.tenses.indicative.past_perfect.indicative_past_perfect_second_person_plural",
    "سبانيشكونجوجاتور_تينسيس_ينديكاتيف_باست_بيرفيكت_ينديكاتيف_باست_بيرفيكت_ثانية_بيرسون_سينجولار": "spanishconjugator.tenses.indicative.past_perfect.indicative_past_perfect_second_person_singular",
    "سبانيشكونجوجاتور_تينسيس_ينديكاتيف_باست_بيرفيكت_ينديكاتيف_باست_بيرفيكت_ثيرد_بيرسون_بلورال": "spanishconjugator.tenses.indicative.past_perfect.indicative_past_perfect_third_person_plural",
    "سبانيشكونجوجاتور_تينسيس_ينديكاتيف_باست_بيرفيكت_ينديكاتيف_باست_بيرفيكت_ثيرد_بيرسون_سينجولار": "spanishconjugator.tenses.indicative.past_perfect.indicative_past_perfect_third_person_singular",
    "سبانيشكونجوجاتور_تينسيس_ينديكاتيف_بريتيريت_ينديكاتيف_بريتيريت": "spanishconjugator.tenses.indicative.preterite.indicative_preterite",
    "سبانيشكونجوجاتور_تينسيس_ينديكاتيف_بريتيريت_ينديكاتيف_بريتيريت_أول_بيرسون_بلورال": "spanishconjugator.tenses.indicative.preterite.indicative_preterite_first_person_plural",
    "سبانيشكونجوجاتور_تينسيس_ينديكاتيف_بريتيريت_ينديكاتيف_بريتيريت_أول_بيرسون_سينجولار": "spanishconjugator.tenses.indicative.preterite.indicative_preterite_first_person_singular",
    "سبانيشكونجوجاتور_تينسيس_ينديكاتيف_بريتيريت_ينديكاتيف_بريتيريت_ثانية_بيرسون_بلورال": "spanishconjugator.tenses.indicative.preterite.indicative_preterite_second_person_plural",
    "سبانيشكونجوجاتور_تينسيس_ينديكاتيف_بريتيريت_ينديكاتيف_بريتيريت_ثانية_بيرسون_سينجولار": "spanishconjugator.tenses.indicative.preterite.indicative_preterite_second_person_singular",
    "سبانيشكونجوجاتور_تينسيس_ينديكاتيف_بريتيريت_ينديكاتيف_بريتيريت_ثيرد_بيرسون_بلورال": "spanishconjugator.tenses.indicative.preterite.indicative_preterite_third_person_plural",
    "سبانيشكونجوجاتور_تينسيس_ينديكاتيف_بريتيريت_ينديكاتيف_بريتيريت_ثيرد_بيرسون_سينجولار": "spanishconjugator.tenses.indicative.preterite.indicative_preterite_third_person_singular",
    "سبانيشكونجوجاتور_تينسيس_ينديكاتيف_بريسينت_بيرفيكت_ينديكاتيف_بريسينت_بيرفيكت": "spanishconjugator.tenses.indicative.present_perfect.indicative_present_perfect",
    "سبانيشكونجوجاتور_تينسيس_ينديكاتيف_بريسينت_بيرفيكت_ينديكاتيف_بريسينت_بيرفيكت_أول_بيرسون_بلورال": "spanishconjugator.tenses.indicative.present_perfect.indicative_present_perfect_first_person_plural",
    "سبانيشكونجوجاتور_تينسيس_ينديكاتيف_بريسينت_بيرفيكت_ينديكاتيف_بريسينت_بيرفيكت_أول_بيرسون_سينجولار": "spanishconjugator.tenses.indicative.present_perfect.indicative_present_perfect_first_person_singular",
    "سبانيشكونجوجاتور_تينسيس_ينديكاتيف_بريسينت_بيرفيكت_ينديكاتيف_بريسينت_بيرفيكت_ثانية_بيرسون_بلورال": "spanishconjugator.tenses.indicative.present_perfect.indicative_present_perfect_second_person_plural",
    "سبانيشكونجوجاتور_تينسيس_ينديكاتيف_بريسينت_بيرفيكت_ينديكاتيف_بريسينت_بيرفيكت_ثانية_بيرسون_سينجولار": "spanishconjugator.tenses.indicative.present_perfect.indicative_present_perfect_second_person_singular",
    "سبانيشكونجوجاتور_تينسيس_ينديكاتيف_بريسينت_بيرفيكت_ينديكاتيف_بريسينت_بيرفيكت_ثيرد_بيرسون_بلورال": "spanishconjugator.tenses.indicative.present_perfect.indicative_present_perfect_third_person_plural",
    "سبانيشكونجوجاتور_تينسيس_ينديكاتيف_بريسينت_بيرفيكت_ينديكاتيف_بريسينت_بيرفيكت_ثيرد_بيرسون_سينجولار": "spanishconjugator.tenses.indicative.present_perfect.indicative_present_perfect_third_person_singular",
    "سبانيشكونجوجاتور_تينسيس_ينديكاتيف_بريسينت_ينديكاتيف_بريسينت": "spanishconjugator.tenses.indicative.present.indicative_present",
    "سبانيشكونجوجاتور_تينسيس_ينديكاتيف_بريسينت_ينديكاتيف_بريسينت_أول_بيرسون_بلورال": "spanishconjugator.tenses.indicative.present.indicative_present_first_person_plural",
    "سبانيشكونجوجاتور_تينسيس_ينديكاتيف_بريسينت_ينديكاتيف_بريسينت_أول_بيرسون_سينجولار": "spanishconjugator.tenses.indicative.present.indicative_present_first_person_singular",
    "سبانيشكونجوجاتور_تينسيس_ينديكاتيف_بريسينت_ينديكاتيف_بريسينت_ثانية_بيرسون_بلورال": "spanishconjugator.tenses.indicative.present.indicative_present_second_person_plural",
    "سبانيشكونجوجاتور_تينسيس_ينديكاتيف_بريسينت_ينديكاتيف_بريسينت_ثانية_بيرسون_سينجولار": "spanishconjugator.tenses.indicative.present.indicative_present_second_person_singular",
    "سبانيشكونجوجاتور_تينسيس_ينديكاتيف_بريسينت_ينديكاتيف_بريسينت_ثيرد_بيرسون_بلورال": "spanishconjugator.tenses.indicative.present.indicative_present_third_person_plural",
    "سبانيشكونجوجاتور_تينسيس_ينديكاتيف_بريسينت_ينديكاتيف_بريسينت_ثيرد_بيرسون_سينجولار": "spanishconjugator.tenses.indicative.present.indicative_present_third_person_singular",
    "سبانيشكونجوجاتور_تينسيس_ينديكاتيف_فوتور_بيرفيكت_ينديكاتيف_فوتور_بيرفيكت": "spanishconjugator.tenses.indicative.future_perfect.indicative_future_perfect",
    "سبانيشكونجوجاتور_تينسيس_ينديكاتيف_فوتور_ينديكاتيف_فوتور": "spanishconjugator.tenses.indicative.future.indicative_future",
    "سبانيشكونجوجاتور_تينسيس_ينديكاتيف_فوتور_ينديكاتيف_فوتور_أول_بيرسون_بلورال": "spanishconjugator.tenses.indicative.future.indicative_future_first_person_plural",
    "سبانيشكونجوجاتور_تينسيس_ينديكاتيف_فوتور_ينديكاتيف_فوتور_أول_بيرسون_سينجولار": "spanishconjugator.tenses.indicative.future.indicative_future_first_person_singular",
    "سبانيشكونجوجاتور_تينسيس_ينديكاتيف_فوتور_ينديكاتيف_فوتور_ثانية_بيرسون_بلورال": "spanishconjugator.tenses.indicative.future.indicative_future_second_person_plural",
    "سبانيشكونجوجاتور_تينسيس_ينديكاتيف_فوتور_ينديكاتيف_فوتور_ثانية_بيرسون_سينجولار": "spanishconjugator.tenses.indicative.future.indicative_future_second_person_singular",
    "سبانيشكونجوجاتور_تينسيس_ينديكاتيف_فوتور_ينديكاتيف_فوتور_ثيرد_بيرسون_بلورال": "spanishconjugator.tenses.indicative.future.indicative_future_third_person_plural",
    "سبانيشكونجوجاتور_تينسيس_ينديكاتيف_فوتور_ينديكاتيف_فوتور_ثيرد_بيرسون_سينجولار": "spanishconjugator.tenses.indicative.future.indicative_future_third_person_singular",
    "سبانيشكونجوجاتور_تينسيس_ينديكاتيف_يمبيرفيكت_ينديكاتيف_يمبيرفيكت": "spanishconjugator.tenses.indicative.imperfect.indicative_imperfect",
    "سبانيشكونجوجاتور_تينسيس_ينديكاتيف_يمبيرفيكت_ينديكاتيف_يمبيرفيكت_أول_بيرسون_بلورال": "spanishconjugator.tenses.indicative.imperfect.indicative_imperfect_first_person_plural",
    "سبانيشكونجوجاتور_تينسيس_ينديكاتيف_يمبيرفيكت_ينديكاتيف_يمبيرفيكت_أول_بيرسون_سينجولار": "spanishconjugator.tenses.indicative.imperfect.indicative_imperfect_first_person_singular",
    "سبانيشكونجوجاتور_تينسيس_ينديكاتيف_يمبيرفيكت_ينديكاتيف_يمبيرفيكت_ثانية_بيرسون_بلورال": "spanishconjugator.tenses.indicative.imperfect.indicative_imperfect_second_person_plural",
    "سبانيشكونجوجاتور_تينسيس_ينديكاتيف_يمبيرفيكت_ينديكاتيف_يمبيرفيكت_ثانية_بيرسون_سينجولار": "spanishconjugator.tenses.indicative.imperfect.indicative_imperfect_second_person_singular",
    "سبانيشكونجوجاتور_تينسيس_ينديكاتيف_يمبيرفيكت_ينديكاتيف_يمبيرفيكت_ثيرد_بيرسون_بلورال": "spanishconjugator.tenses.indicative.imperfect.indicative_imperfect_third_person_plural",
    "سبانيشكونجوجاتور_تينسيس_ينديكاتيف_يمبيرفيكت_ينديكاتيف_يمبيرفيكت_ثيرد_بيرسون_سينجولار": "spanishconjugator.tenses.indicative.imperfect.indicative_imperfect_third_person_singular",
    "سبانيشكونجوجاتور_سبانيش_كونجوجاتور_كونجوجاتور": "spanishconjugator.SpanishConjugator.Conjugator",
    "سبانيشكونجوجاتور_سبانيش_كونجوجاتور_كونجوجاتور_كونجوجات": "spanishconjugator.SpanishConjugator.Conjugator.conjugate",
    "سبانيشكونجوجاتور_سبانيش_كونجوجاتور_كونجوجاتور_كونجوجات_تينس_مود": "spanishconjugator.SpanishConjugator.Conjugator.conjugate_tense_mood",
}

SPANISHCONJUGATOR_CONSTS = {
    "سبانيشكونجوجاتور_يريجولارس_يريجولار_قاموس_SPACE": "spanishconjugator.irregulars.irregular_dict.SPACE",
}

IMPORT_MODULES = ['spanishconjugator', 'spanishconjugator.SpanishConjugator', 'spanishconjugator.irregulars.irregular_dict', 'spanishconjugator.tenses.conditional.perfect', 'spanishconjugator.tenses.conditional.simple_conditional', 'spanishconjugator.tenses.imperative.affirmative', 'spanishconjugator.tenses.imperative.negative', 'spanishconjugator.tenses.indicative.future', 'spanishconjugator.tenses.indicative.future_perfect', 'spanishconjugator.tenses.indicative.imperfect', 'spanishconjugator.tenses.indicative.past_anterior', 'spanishconjugator.tenses.indicative.past_perfect', 'spanishconjugator.tenses.indicative.present', 'spanishconjugator.tenses.indicative.present_perfect', 'spanishconjugator.tenses.indicative.preterite', 'spanishconjugator.tenses.subjunctive.future', 'spanishconjugator.tenses.subjunctive.future_perfect', 'spanishconjugator.tenses.subjunctive.imperfect', 'spanishconjugator.tenses.subjunctive.imperfect_se', 'spanishconjugator.tenses.subjunctive.pluperfect', 'spanishconjugator.tenses.subjunctive.present', 'spanishconjugator.tenses.subjunctive.present_perfect']
IMPORT_CHECK = r"(?<![\w.])(?:spanishconjugator)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SPANISHCONJUGATOR_HELP = [
    "# spanishconjugator - مكتبة spanishconjugator للغة APL",
]

_SPANISHCONJUGATOR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _spanishconjugator_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SPANISHCONJUGATOR_CONSTS:
        return SPANISHCONJUGATOR_CONSTS[word]
    if word in SPANISHCONJUGATOR_FUNCS:
        return SPANISHCONJUGATOR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SPANISHCONJUGATOR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SPANISHCONJUGATOR_TOKEN.sub(_spanishconjugator_replace, text)
