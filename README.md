Last updated: 2026-12-19

# مكتبة ptemcee للغة APL

مكتبة ptemcee للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `ptemcee`.

## التثبيت

```
عمار مكتبة تحميل ptemcee
```

أو من داخل مشروعك:

```apl
استورد ptemcee
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `ptemcee`، فلازم تكون متسطبة:

```
pip install ptemcee
```

## الكلمات اللي بتضيفها

**19 عنصراً عربياً** (الدوال: 19، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بي_تي_إم_سي_إي_إي_سامبلير_افتراضي_بيتا_لادير` | `ptemcee.sampler.default_beta_ladder` | دالة |
| `بي_تي_إم_سي_إي_إي_سامبلير_سامبلير` | `ptemcee.sampler.Sampler` | دالة |
| `بي_تي_إم_سي_إي_إي_سامبلير_سامبلير_جلب_اوتوكور_وقت` | `ptemcee.sampler.Sampler.get_autocorr_time` | دالة |
| `بي_تي_إم_سي_إي_إي_سامبلير_سامبلير_ريسيت` | `ptemcee.sampler.Sampler.reset` | دالة |
| `بي_تي_إم_سي_إي_إي_سامبلير_سامبلير_سجل_يفيدينك_يستيمات` | `ptemcee.sampler.Sampler.log_evidence_estimate` | دالة |
| `بي_تي_إم_سي_إي_إي_سامبلير_سامبلير_شغّل_مكمك` | `ptemcee.sampler.Sampler.run_mcmc` | دالة |
| `بي_تي_إم_سي_إي_إي_سامبلير_سامبلير_عينة` | `ptemcee.sampler.Sampler.sample` | دالة |
| `بي_تي_إم_سي_إي_إي_سامبلير_ليك_بريور_يفالواتور` | `ptemcee.sampler.LikePriorEvaluator` | دالة |
| `بي_تي_إم_سي_إي_إي_مبي_بول_MPI_بول` | `ptemcee.mpi_pool.MPIPool` | دالة |
| `بي_تي_إم_سي_إي_إي_مبي_بول_MPI_بول_أغلق` | `ptemcee.mpi_pool.MPIPool.close` | دالة |
| `بي_تي_إم_سي_إي_إي_مبي_بول_MPI_بول_انتظار` | `ptemcee.mpi_pool.MPIPool.wait` | دالة |
| `بي_تي_إم_سي_إي_إي_مبي_بول_MPI_بول_بكاست` | `ptemcee.mpi_pool.MPIPool.bcast` | دالة |
| `بي_تي_إم_سي_إي_إي_مبي_بول_MPI_بول_طبّق` | `ptemcee.mpi_pool.MPIPool.map` | دالة |
| `بي_تي_إم_سي_إي_إي_مبي_بول_MPI_بول_هل_ماستير` | `ptemcee.mpi_pool.MPIPool.is_master` | دالة |
| `بي_تي_إم_سي_إي_إي_وتيل_اوتوكور_فونكتيون` | `ptemcee.util.autocorr_function` | دالة |
| `بي_تي_إم_سي_إي_إي_وتيل_اوتوكور_ينتيجراتيد_وقت` | `ptemcee.util.autocorr_integrated_time` | دالة |
| `بي_تي_إم_سي_إي_إي_وتيل_ثيرموديناميك_ينتيجراتيون_سجل_يفيدينك` | `ptemcee.util.thermodynamic_integration_log_evidence` | دالة |
| `بي_تي_إم_سي_إي_إي_ينتيروبتيبل_بول_ينتيروبتيبل_بول` | `ptemcee.interruptible_pool.InterruptiblePool` | دالة |
| `بي_تي_إم_سي_إي_إي_ينتيروبتيبل_بول_ينتيروبتيبل_بول_طبّق` | `ptemcee.interruptible_pool.InterruptiblePool.map` | دالة |
