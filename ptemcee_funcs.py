"""مولّد تلقائياً — مكتبة ptemcee لـ APL.

مكتبة ptemcee للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ptemcee، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PTEMCEE_FUNCS = {
    "بي_تي_إم_سي_إي_إي_سامبلير_افتراضي_بيتا_لادير": "ptemcee.sampler.default_beta_ladder",
    "بي_تي_إم_سي_إي_إي_سامبلير_سامبلير": "ptemcee.sampler.Sampler",
    "بي_تي_إم_سي_إي_إي_سامبلير_سامبلير_جلب_اوتوكور_وقت": "ptemcee.sampler.Sampler.get_autocorr_time",
    "بي_تي_إم_سي_إي_إي_سامبلير_سامبلير_ريسيت": "ptemcee.sampler.Sampler.reset",
    "بي_تي_إم_سي_إي_إي_سامبلير_سامبلير_سجل_يفيدينك_يستيمات": "ptemcee.sampler.Sampler.log_evidence_estimate",
    "بي_تي_إم_سي_إي_إي_سامبلير_سامبلير_شغّل_مكمك": "ptemcee.sampler.Sampler.run_mcmc",
    "بي_تي_إم_سي_إي_إي_سامبلير_سامبلير_عينة": "ptemcee.sampler.Sampler.sample",
    "بي_تي_إم_سي_إي_إي_سامبلير_ليك_بريور_يفالواتور": "ptemcee.sampler.LikePriorEvaluator",
    "بي_تي_إم_سي_إي_إي_مبي_بول_MPI_بول": "ptemcee.mpi_pool.MPIPool",
    "بي_تي_إم_سي_إي_إي_مبي_بول_MPI_بول_أغلق": "ptemcee.mpi_pool.MPIPool.close",
    "بي_تي_إم_سي_إي_إي_مبي_بول_MPI_بول_انتظار": "ptemcee.mpi_pool.MPIPool.wait",
    "بي_تي_إم_سي_إي_إي_مبي_بول_MPI_بول_بكاست": "ptemcee.mpi_pool.MPIPool.bcast",
    "بي_تي_إم_سي_إي_إي_مبي_بول_MPI_بول_طبّق": "ptemcee.mpi_pool.MPIPool.map",
    "بي_تي_إم_سي_إي_إي_مبي_بول_MPI_بول_هل_ماستير": "ptemcee.mpi_pool.MPIPool.is_master",
    "بي_تي_إم_سي_إي_إي_وتيل_اوتوكور_فونكتيون": "ptemcee.util.autocorr_function",
    "بي_تي_إم_سي_إي_إي_وتيل_اوتوكور_ينتيجراتيد_وقت": "ptemcee.util.autocorr_integrated_time",
    "بي_تي_إم_سي_إي_إي_وتيل_ثيرموديناميك_ينتيجراتيون_سجل_يفيدينك": "ptemcee.util.thermodynamic_integration_log_evidence",
    "بي_تي_إم_سي_إي_إي_ينتيروبتيبل_بول_ينتيروبتيبل_بول": "ptemcee.interruptible_pool.InterruptiblePool",
    "بي_تي_إم_سي_إي_إي_ينتيروبتيبل_بول_ينتيروبتيبل_بول_طبّق": "ptemcee.interruptible_pool.InterruptiblePool.map",
}

PTEMCEE_CONSTS = {
}

IMPORT_MODULES = ['ptemcee', 'ptemcee.interruptible_pool', 'ptemcee.mpi_pool', 'ptemcee.sampler', 'ptemcee.util']
IMPORT_CHECK = r"(?<![\w.])(?:ptemcee)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PTEMCEE_HELP = [
    "# ptemcee - مكتبة ptemcee للغة APL",
]

_PTEMCEE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ptemcee_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PTEMCEE_CONSTS:
        return PTEMCEE_CONSTS[word]
    if word in PTEMCEE_FUNCS:
        return PTEMCEE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PTEMCEE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PTEMCEE_TOKEN.sub(_ptemcee_replace, text)
