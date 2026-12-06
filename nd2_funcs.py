"""مولّد تلقائياً — مكتبة nd2 لـ APL.

مكتبة nd2 للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية nd2، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ND2_FUNCS = {
    "ند_2_ستروكتوريس_NE_وقت_لوب": "nd2.structures.NETimeLoop",
    "ند_2_ستروكتوريس_NE_وقت_لوب_بارامس": "nd2.structures.NETimeLoopParams",
    "ند_2_ستروكتوريس_PFS_ستاتوس": "nd2.structures.PFSStatus",
    "ند_2_ستروكتوريس_ROI": "nd2.structures.ROI",
    "ند_2_ستروكتوريس_T": "nd2.structures.T",
    "ند_2_ستروكتوريس_XYZ_بوينت": "nd2.structures.XYZPoint",
    "ند_2_ستروكتوريس_XY_بوس_لوب": "nd2.structures.XYPosLoop",
    "ند_2_ستروكتوريس_XY_بوس_لوب_بارامس": "nd2.structures.XYPosLoopParams",
    "ند_2_ستروكتوريس_XY_بوينت": "nd2.structures.XYPoint",
    "ند_2_ستروكتوريس_Z_ستاك_لوب": "nd2.structures.ZStackLoop",
    "ند_2_ستروكتوريس_Z_ستاك_لوب_بارامس": "nd2.structures.ZStackLoopParams",
    "ند_2_ستروكتوريس_اتريبوتيس": "nd2.structures.Attributes",
    "ند_2_ستروكتوريس_انيم_بارام": "nd2.structures.AnimParam",
    "ند_2_ستروكتوريس_بوسيتيون": "nd2.structures.Position",
    "ند_2_ستروكتوريس_بوكس_شاب": "nd2.structures.BoxShape",
    "ند_2_ستروكتوريس_بيريود": "nd2.structures.Period",
    "ند_2_ستروكتوريس_بيريود_ديف": "nd2.structures.PeriodDiff",
    "ند_2_ستروكتوريس_تشانيل": "nd2.structures.Channel",
    "ند_2_ستروكتوريس_تشانيل_ميتا": "nd2.structures.ChannelMeta",
    "ند_2_ستروكتوريس_روي_شاب_نوع": "nd2.structures.RoiShapeType",
    "ند_2_ستروكتوريس_روي_معلومات": "nd2.structures.RoiInfo",
    "ند_2_ستروكتوريس_سبيكت_لوب": "nd2.structures.SpectLoop",
    "ند_2_ستروكتوريس_ستاج_بوسيتيون": "nd2.structures.StagePosition",
    "ند_2_ستروكتوريس_ستيمولاتيون_يفينت": "nd2.structures.StimulationEvent",
    "ند_2_ستروكتوريس_سكوب_نوع": "nd2.structures.ScopeType",
    "ند_2_ستروكتوريس_فرام_تشانيل": "nd2.structures.FrameChannel",
    "ند_2_ستروكتوريس_فرام_ميتاداتا": "nd2.structures.FrameMetadata",
    "ند_2_ستروكتوريس_فولوم": "nd2.structures.Volume",
    "ند_2_ستروكتوريس_كوردينات": "nd2.structures.Coordinate",
    "ند_2_ستروكتوريس_كوستوم_لوب": "nd2.structures.CustomLoop",
    "ند_2_ستروكتوريس_كولور": "nd2.structures.Color",
    "ند_2_ستروكتوريس_كولور_اس_ابجر_و_4": "nd2.structures.Color.as_abgr_u4",
    "ند_2_ستروكتوريس_كولور_اس_هيكس": "nd2.structures.Color.as_hex",
    "ند_2_ستروكتوريس_كولور_فروم_ابجر_و_4": "nd2.structures.Color.from_abgr_u4",
    "ند_2_ستروكتوريس_كونتينتس": "nd2.structures.Contents",
    "ند_2_ستروكتوريس_لوب_نوع": "nd2.structures.LoopType",
    "ند_2_ستروكتوريس_لوب_ينديسيس": "nd2.structures.LoopIndices",
    "ند_2_ستروكتوريس_ميتاداتا": "nd2.structures.Metadata",
    "ند_2_ستروكتوريس_ميكروسكوب": "nd2.structures.Microscope",
    "ند_2_ستروكتوريس_نص_معلومات": "nd2.structures.TextInfo",
    "ند_2_ستروكتوريس_وقت_ستامب": "nd2.structures.TimeStamp",
    "ند_2_ستروكتوريس_وقت_لوب": "nd2.structures.TimeLoop",
    "ند_2_ستروكتوريس_وقت_لوب_بارامس": "nd2.structures.TimeLoopParams",
    "ند_2_ستروكتوريس_يكسبيريمينت_يفينت": "nd2.structures.ExperimentEvent",
    "ند_2_ستروكتوريس_يكستروديد_شاب": "nd2.structures.ExtrudedShape",
    "ند_2_ستروكتوريس_ينتيرب_نوع": "nd2.structures.InterpType",
    "ند_2_فهرس_ريكورد": "nd2.index.Record",
    "ند_2_فهرس_فهرس_فيليس": "nd2.index.index_files",
    "ند_2_فهرس_فهرس_ملف": "nd2.index.index_file",
    "ند_2_فهرس_مين": "nd2.index.main",
}

ND2_CONSTS = {
    "ند_2_TYPE_تشيكينج": "nd2.TYPE_CHECKING",
    "ند_2_جوبس_أنواع_TYPE_تشيكينج": "nd2.jobs.types.TYPE_CHECKING",
    "ند_2_ستروكتوريس_PFS_ستاتوس_ERROR": "nd2.structures.PFSStatus.ERROR",
    "ند_2_ستروكتوريس_PFS_ستاتوس_IN_RANGE": "nd2.structures.PFSStatus.IN_RANGE",
    "ند_2_ستروكتوريس_PFS_ستاتوس_OUT_OF_RANGE": "nd2.structures.PFSStatus.OUT_OF_RANGE",
    "ند_2_ستروكتوريس_PFS_ستاتوس_OUT_OF_RANGE_وبتيكس": "nd2.structures.PFSStatus.OUT_OF_RANGE_OPTICS",
    "ند_2_ستروكتوريس_PFS_ستاتوس_ديسابليد": "nd2.structures.PFSStatus.DISABLED",
    "ند_2_ستروكتوريس_PFS_ستاتوس_سيرتش_فيليد": "nd2.structures.PFSStatus.SEARCH_FAILED",
    "ند_2_ستروكتوريس_PFS_ستاتوس_سيرتشينج": "nd2.structures.PFSStatus.SEARCHING",
    "ند_2_ستروكتوريس_PFS_ستاتوس_فوكوسيد": "nd2.structures.PFSStatus.FOCUSED",
    "ند_2_ستروكتوريس_TYPE_تشيكينج": "nd2.structures.TYPE_CHECKING",
    "ند_2_فهرس_TIME_فورمات": "nd2.index.TIME_FORMAT",
    "ند_2_فهرس_TYPE_تشيكينج": "nd2.index.TYPE_CHECKING",
}

IMPORT_MODULES = ['nd2', 'nd2.index', 'nd2.jobs.types', 'nd2.structures']
IMPORT_CHECK = r"(?<![\w.])(?:nd2)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ND2_HELP = [
    "# nd2 - مكتبة nd2 للغة APL",
]

_ND2_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _nd2_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ND2_CONSTS:
        return ND2_CONSTS[word]
    if word in ND2_FUNCS:
        return ND2_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ND2_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ND2_TOKEN.sub(_nd2_replace, text)
