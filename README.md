Last updated: 2026-12-08

# مكتبة isotope_rag للغة APL

مكتبة isotope للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `isotope`.

## التثبيت

```
عمار مكتبة تحميل isotope_rag
```

أو من داخل مشروعك:

```apl
استورد isotope
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `isotope`، فلازم تكون متسطبة:

```
pip install isotope-rag
```

## الكلمات اللي بتضيفها

**171 عنصراً عربياً** (الدوال: 161، الثوابت: 10).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `يسوتوب_اتوميزير_أساس_اتوميزير` | `isotope.atomizer.base.Atomizer` | دالة |
| `يسوتوب_اتوميزير_أساس_اتوميزير_اتوميز` | `isotope.atomizer.base.Atomizer.atomize` | دالة |
| `يسوتوب_اتوميزير_سينتينك_سينتينك_اتوميزير` | `isotope.atomizer.sentence.SentenceAtomizer` | دالة |
| `يسوتوب_اتوميزير_سينتينك_سينتينك_اتوميزير_اتوميز` | `isotope.atomizer.sentence.SentenceAtomizer.atomize` | دالة |
| `يسوتوب_اتوميزير_لم_LLM_اتوميزير` | `isotope.atomizer.llm.LLMAtomizer` | دالة |
| `يسوتوب_اتوميزير_لم_LLM_اتوميزير_اتوميز` | `isotope.atomizer.llm.LLMAtomizer.atomize` | دالة |
| `يسوتوب_بروفيديرس_أساس_LLM_كلينت` | `isotope.providers.base.LLMClient` | دالة |
| `يسوتوب_بروفيديرس_أساس_LLM_كلينت_اكومبليت` | `isotope.providers.base.LLMClient.acomplete` | دالة |
| `يسوتوب_بروفيديرس_أساس_LLM_كلينت_كومبليت` | `isotope.providers.base.LLMClient.complete` | دالة |
| `يسوتوب_بروفيديرس_أساس_يمبيدينج_كلينت` | `isotope.providers.base.EmbeddingClient` | دالة |
| `يسوتوب_بروفيديرس_أساس_يمبيدينج_كلينت_يمبيد` | `isotope.providers.base.EmbeddingClient.embed` | دالة |
| `يسوتوب_بروفيديرس_تشات_موديلس` | `isotope.providers.ChatModels` | دالة |
| `يسوتوب_بروفيديرس_يمبيدينج_موديلس` | `isotope.providers.EmbeddingModels` | دالة |
| `يسوتوب_تشروما_يمبيديد_كويستيون_ستور` | `isotope.ChromaEmbeddedQuestionStore` | دالة |
| `يسوتوب_ريتريفير_ريتريفير` | `isotope.retriever.Retriever` | دالة |
| `يسوتوب_ريتريفير_ريتريفير_جلب_انسوير` | `isotope.retriever.Retriever.get_answer` | دالة |
| `يسوتوب_ريتريفير_ريتريفير_جلب_كونتيكست` | `isotope.retriever.Retriever.get_context` | دالة |
| `يسوتوب_ستوريس_أساس_اتوم_ستور` | `isotope.stores.base.AtomStore` | دالة |
| `يسوتوب_ستوريس_أساس_اتوم_ستور_احذف_حسب_مقطع_يدس` | `isotope.stores.base.AtomStore.delete_by_chunk_ids` | دالة |
| `يسوتوب_ستوريس_أساس_اتوم_ستور_بوت` | `isotope.stores.base.AtomStore.put` | دالة |
| `يسوتوب_ستوريس_أساس_اتوم_ستور_بوت_كثير` | `isotope.stores.base.AtomStore.put_many` | دالة |
| `يسوتوب_ستوريس_أساس_اتوم_ستور_جلب` | `isotope.stores.base.AtomStore.get` | دالة |
| `يسوتوب_ستوريس_أساس_اتوم_ستور_جلب_حسب_مقطع` | `isotope.stores.base.AtomStore.get_by_chunk` | دالة |
| `يسوتوب_ستوريس_أساس_اتوم_ستور_عدد_اتومس` | `isotope.stores.base.AtomStore.count_atoms` | دالة |
| `يسوتوب_ستوريس_أساس_اتوم_ستور_قائمة_مقطع_يدس` | `isotope.stores.base.AtomStore.list_chunk_ids` | دالة |
| `يسوتوب_ستوريس_أساس_ساورك_ريجيستري` | `isotope.stores.base.SourceRegistry` | دالة |
| `يسوتوب_ستوريس_أساس_ساورك_ريجيستري_احذف` | `isotope.stores.base.SourceRegistry.delete` | دالة |
| `يسوتوب_ستوريس_أساس_ساورك_ريجيستري_جلب_هاش` | `isotope.stores.base.SourceRegistry.get_hash` | دالة |
| `يسوتوب_ستوريس_أساس_ساورك_ريجيستري_ضبط_هاش` | `isotope.stores.base.SourceRegistry.set_hash` | دالة |
| `يسوتوب_ستوريس_أساس_ساورك_ريجيستري_قائمة_ساورسيس` | `isotope.stores.base.SourceRegistry.list_sources` | دالة |
| `يسوتوب_ستوريس_أساس_مقطع_ستور` | `isotope.stores.base.ChunkStore` | دالة |
| `يسوتوب_ستوريس_أساس_مقطع_ستور_احذف` | `isotope.stores.base.ChunkStore.delete` | دالة |
| `يسوتوب_ستوريس_أساس_مقطع_ستور_احذف_حسب_ساورك` | `isotope.stores.base.ChunkStore.delete_by_source` | دالة |
| `يسوتوب_ستوريس_أساس_مقطع_ستور_احذف_كثير` | `isotope.stores.base.ChunkStore.delete_many` | دالة |
| `يسوتوب_ستوريس_أساس_مقطع_ستور_بوت` | `isotope.stores.base.ChunkStore.put` | دالة |
| `يسوتوب_ستوريس_أساس_مقطع_ستور_بوت_كثير` | `isotope.stores.base.ChunkStore.put_many` | دالة |
| `يسوتوب_ستوريس_أساس_مقطع_ستور_جلب` | `isotope.stores.base.ChunkStore.get` | دالة |
| `يسوتوب_ستوريس_أساس_مقطع_ستور_جلب_حسب_ساورك` | `isotope.stores.base.ChunkStore.get_by_source` | دالة |
| `يسوتوب_ستوريس_أساس_مقطع_ستور_جلب_كثير` | `isotope.stores.base.ChunkStore.get_many` | دالة |
| `يسوتوب_ستوريس_أساس_مقطع_ستور_جلب_مقطع_يدس_حسب_ساورك` | `isotope.stores.base.ChunkStore.get_chunk_ids_by_source` | دالة |
| `يسوتوب_ستوريس_أساس_مقطع_ستور_عدد_تشونكس` | `isotope.stores.base.ChunkStore.count_chunks` | دالة |
| `يسوتوب_ستوريس_أساس_مقطع_ستور_قائمة_ساورسيس` | `isotope.stores.base.ChunkStore.list_sources` | دالة |
| `يسوتوب_ستوريس_أساس_يمبيديد_كويستيون_ستور` | `isotope.stores.base.EmbeddedQuestionStore` | دالة |
| `يسوتوب_ستوريس_أساس_يمبيديد_كويستيون_ستور_أضف` | `isotope.stores.base.EmbeddedQuestionStore.add` | دالة |
| `يسوتوب_ستوريس_أساس_يمبيديد_كويستيون_ستور_احذف_حسب_مقطع_يدس` | `isotope.stores.base.EmbeddedQuestionStore.delete_by_chunk_ids` | دالة |
| `يسوتوب_ستوريس_أساس_يمبيديد_كويستيون_ستور_سيرتش` | `isotope.stores.base.EmbeddedQuestionStore.search` | دالة |
| `يسوتوب_ستوريس_أساس_يمبيديد_كويستيون_ستور_عدد_كويستيونس` | `isotope.stores.base.EmbeddedQuestionStore.count_questions` | دالة |
| `يسوتوب_ستوريس_أساس_يمبيديد_كويستيون_ستور_قائمة_مقطع_يدس` | `isotope.stores.base.EmbeddedQuestionStore.list_chunk_ids` | دالة |
| `يسوتوب_ستوريس_ساورك_ريجيستري_SQ_ليت_ساورك_ريجيستري` | `isotope.stores.source_registry.SQLiteSourceRegistry` | دالة |
| `يسوتوب_ستوريس_ساورك_ريجيستري_SQ_ليت_ساورك_ريجيستري_احذف` | `isotope.stores.source_registry.SQLiteSourceRegistry.delete` | دالة |
| `يسوتوب_ستوريس_ساورك_ريجيستري_SQ_ليت_ساورك_ريجيستري_جلب_هاش` | `isotope.stores.source_registry.SQLiteSourceRegistry.get_hash` | دالة |
| `يسوتوب_ستوريس_ساورك_ريجيستري_SQ_ليت_ساورك_ريجيستري_ضبط_هاش` | `isotope.stores.source_registry.SQLiteSourceRegistry.set_hash` | دالة |
| `يسوتوب_ستوريس_ساورك_ريجيستري_SQ_ليت_ساورك_ريجيستري_قائمة_ساورسيس` | `isotope.stores.source_registry.SQLiteSourceRegistry.list_sources` | دالة |
| `يسوتوب_ستوريس_سقليت_اتوم_SQ_ليت_اتوم_ستور` | `isotope.stores.sqlite_atom.SQLiteAtomStore` | دالة |
| `يسوتوب_ستوريس_سقليت_اتوم_SQ_ليت_اتوم_ستور_احذف_حسب_مقطع_يدس` | `isotope.stores.sqlite_atom.SQLiteAtomStore.delete_by_chunk_ids` | دالة |
| `يسوتوب_ستوريس_سقليت_اتوم_SQ_ليت_اتوم_ستور_بوت` | `isotope.stores.sqlite_atom.SQLiteAtomStore.put` | دالة |
| `يسوتوب_ستوريس_سقليت_اتوم_SQ_ليت_اتوم_ستور_بوت_كثير` | `isotope.stores.sqlite_atom.SQLiteAtomStore.put_many` | دالة |
| `يسوتوب_ستوريس_سقليت_اتوم_SQ_ليت_اتوم_ستور_جلب` | `isotope.stores.sqlite_atom.SQLiteAtomStore.get` | دالة |
| `يسوتوب_ستوريس_سقليت_اتوم_SQ_ليت_اتوم_ستور_جلب_حسب_مقطع` | `isotope.stores.sqlite_atom.SQLiteAtomStore.get_by_chunk` | دالة |
| `يسوتوب_ستوريس_سقليت_اتوم_SQ_ليت_اتوم_ستور_عدد_اتومس` | `isotope.stores.sqlite_atom.SQLiteAtomStore.count_atoms` | دالة |
| `يسوتوب_ستوريس_سقليت_اتوم_SQ_ليت_اتوم_ستور_قائمة_مقطع_يدس` | `isotope.stores.sqlite_atom.SQLiteAtomStore.list_chunk_ids` | دالة |
| `يسوتوب_ستوريس_سقليت_مقطع_SQ_ليت_مقطع_ستور` | `isotope.stores.sqlite_chunk.SQLiteChunkStore` | دالة |
| `يسوتوب_ستوريس_سقليت_مقطع_SQ_ليت_مقطع_ستور_احذف` | `isotope.stores.sqlite_chunk.SQLiteChunkStore.delete` | دالة |
| `يسوتوب_ستوريس_سقليت_مقطع_SQ_ليت_مقطع_ستور_احذف_حسب_ساورك` | `isotope.stores.sqlite_chunk.SQLiteChunkStore.delete_by_source` | دالة |
| `يسوتوب_ستوريس_سقليت_مقطع_SQ_ليت_مقطع_ستور_احذف_كثير` | `isotope.stores.sqlite_chunk.SQLiteChunkStore.delete_many` | دالة |
| `يسوتوب_ستوريس_سقليت_مقطع_SQ_ليت_مقطع_ستور_بوت` | `isotope.stores.sqlite_chunk.SQLiteChunkStore.put` | دالة |
| `يسوتوب_ستوريس_سقليت_مقطع_SQ_ليت_مقطع_ستور_بوت_كثير` | `isotope.stores.sqlite_chunk.SQLiteChunkStore.put_many` | دالة |
| `يسوتوب_ستوريس_سقليت_مقطع_SQ_ليت_مقطع_ستور_جلب` | `isotope.stores.sqlite_chunk.SQLiteChunkStore.get` | دالة |
| `يسوتوب_ستوريس_سقليت_مقطع_SQ_ليت_مقطع_ستور_جلب_حسب_ساورك` | `isotope.stores.sqlite_chunk.SQLiteChunkStore.get_by_source` | دالة |
| `يسوتوب_ستوريس_سقليت_مقطع_SQ_ليت_مقطع_ستور_جلب_كثير` | `isotope.stores.sqlite_chunk.SQLiteChunkStore.get_many` | دالة |
| `يسوتوب_ستوريس_سقليت_مقطع_SQ_ليت_مقطع_ستور_جلب_مقطع_يدس_حسب_ساورك` | `isotope.stores.sqlite_chunk.SQLiteChunkStore.get_chunk_ids_by_source` | دالة |
| `يسوتوب_ستوريس_سقليت_مقطع_SQ_ليت_مقطع_ستور_عدد_تشونكس` | `isotope.stores.sqlite_chunk.SQLiteChunkStore.count_chunks` | دالة |
| `يسوتوب_ستوريس_سقليت_مقطع_SQ_ليت_مقطع_ستور_قائمة_ساورسيس` | `isotope.stores.sqlite_chunk.SQLiteChunkStore.list_sources` | دالة |
| `يسوتوب_سيتينجس_سيتينجس` | `isotope.settings.Settings` | دالة |
| `يسوتوب_كلي_إعداد` | `isotope.cli.config` | دالة |
| `يسوتوب_كلي_احذف` | `isotope.cli.delete` | دالة |
| `يسوتوب_كلي_جد_إعداد_ملف` | `isotope.cli.find_config_file` | دالة |
| `يسوتوب_كلي_جلب_ستوريس` | `isotope.cli.get_stores` | دالة |
| `يسوتوب_كلي_جلب_يسوتوب` | `isotope.cli.get_isotope` | دالة |
| `يسوتوب_كلي_حمّل_إعداد` | `isotope.cli.load_config` | دالة |
| `يسوتوب_كلي_ستاتوس` | `isotope.cli.status` | دالة |
| `يسوتوب_كلي_ستور_بوندل` | `isotope.cli.StoreBundle` | دالة |
| `يسوتوب_كلي_فيرسيون_رد_نداء` | `isotope.cli.version_callback` | دالة |
| `يسوتوب_كلي_قائمة_ساورسيس` | `isotope.cli.list_sources` | دالة |
| `يسوتوب_كلي_كويري` | `isotope.cli.query` | دالة |
| `يسوتوب_كلي_مين` | `isotope.cli.main` | دالة |
| `يسوتوب_كلي_يمبورت_كلاس` | `isotope.cli.import_class` | دالة |
| `يسوتوب_كلي_ينجيست` | `isotope.cli.ingest` | دالة |
| `يسوتوب_كلي_ينيت` | `isotope.cli.init` | دالة |
| `يسوتوب_كونفيجوراتيون_أساس_بروفيدير_إعداد` | `isotope.configuration.base.ProviderConfig` | دالة |
| `يسوتوب_كونفيجوراتيون_أساس_بروفيدير_إعداد_بويلد_اتوميزير` | `isotope.configuration.base.ProviderConfig.build_atomizer` | دالة |
| `يسوتوب_كونفيجوراتيون_أساس_بروفيدير_إعداد_بويلد_كويستيون_جينيراتور` | `isotope.configuration.base.ProviderConfig.build_question_generator` | دالة |
| `يسوتوب_كونفيجوراتيون_أساس_بروفيدير_إعداد_بويلد_لم_كلينت` | `isotope.configuration.base.ProviderConfig.build_llm_client` | دالة |
| `يسوتوب_كونفيجوراتيون_أساس_بروفيدير_إعداد_بويلد_يمبيدير` | `isotope.configuration.base.ProviderConfig.build_embedder` | دالة |
| `يسوتوب_كونفيجوراتيون_أساس_ستوراج_إعداد` | `isotope.configuration.base.StorageConfig` | دالة |
| `يسوتوب_كونفيجوراتيون_أساس_ستوراج_إعداد_بويلد_ستوريس` | `isotope.configuration.base.StorageConfig.build_stores` | دالة |
| `يسوتوب_كونفيجوراتيون_بروفيديرس_ليتيلم_ليت_LLM_بروفيدير` | `isotope.configuration.providers.litellm.LiteLLMProvider` | دالة |
| `يسوتوب_كونفيجوراتيون_بروفيديرس_ليتيلم_ليت_LLM_بروفيدير_بويلد_اتوميزير` | `isotope.configuration.providers.litellm.LiteLLMProvider.build_atomizer` | دالة |
| `يسوتوب_كونفيجوراتيون_بروفيديرس_ليتيلم_ليت_LLM_بروفيدير_بويلد_كويستيون_جينيراتور` | `isotope.configuration.providers.litellm.LiteLLMProvider.build_question_generator` | دالة |
| `يسوتوب_كونفيجوراتيون_بروفيديرس_ليتيلم_ليت_LLM_بروفيدير_بويلد_لم_كلينت` | `isotope.configuration.providers.litellm.LiteLLMProvider.build_llm_client` | دالة |
| `يسوتوب_كونفيجوراتيون_بروفيديرس_ليتيلم_ليت_LLM_بروفيدير_بويلد_يمبيدير` | `isotope.configuration.providers.litellm.LiteLLMProvider.build_embedder` | دالة |
| `يسوتوب_كونفيجوراتيون_ستوراج_لوكال_لوكال_ستوراج` | `isotope.configuration.storage.local.LocalStorage` | دالة |
| `يسوتوب_كونفيجوراتيون_ستوراج_لوكال_لوكال_ستوراج_بويلد_ستوريس` | `isotope.configuration.storage.local.LocalStorage.build_stores` | دالة |
| `يسوتوب_كويستيون_جينيراتور_أساس_كويستيون_جينيراتور` | `isotope.question_generator.base.QuestionGenerator` | دالة |
| `يسوتوب_كويستيون_جينيراتور_أساس_كويستيون_جينيراتور_اجينيرات` | `isotope.question_generator.base.QuestionGenerator.agenerate` | دالة |
| `يسوتوب_كويستيون_جينيراتور_أساس_كويستيون_جينيراتور_اجينيرات_باتش` | `isotope.question_generator.base.QuestionGenerator.agenerate_batch` | دالة |
| `يسوتوب_كويستيون_جينيراتور_أساس_كويستيون_جينيراتور_جينيرات` | `isotope.question_generator.base.QuestionGenerator.generate` | دالة |
| `يسوتوب_كويستيون_جينيراتور_ديفيرسيتي_صفّي_ديفيرسيتي_صفّي` | `isotope.question_generator.diversity_filter.DiversityFilter` | دالة |
| `يسوتوب_كويستيون_جينيراتور_ديفيرسيتي_صفّي_ديفيرسيتي_صفّي_صفّي` | `isotope.question_generator.diversity_filter.DiversityFilter.filter` | دالة |
| `يسوتوب_كويستيون_جينيراتور_ديفيرسيتي_صفّي_ديفيرسيتي_صفّي_صفّي_حسب_سكوب` | `isotope.question_generator.diversity_filter.DiversityFilter.filter_by_scope` | دالة |
| `يسوتوب_كويستيون_جينيراتور_كلينت_كلينت_كويستيون_جينيراتور` | `isotope.question_generator.client.ClientQuestionGenerator` | دالة |
| `يسوتوب_كويستيون_جينيراتور_كلينت_كلينت_كويستيون_جينيراتور_اجينيرات` | `isotope.question_generator.client.ClientQuestionGenerator.agenerate` | دالة |
| `يسوتوب_كويستيون_جينيراتور_كلينت_كلينت_كويستيون_جينيراتور_جينيرات` | `isotope.question_generator.client.ClientQuestionGenerator.generate` | دالة |
| `يسوتوب_كويستيون_جينيراتور_يكسيبتيونس_باتش_جينيراتيون_خطأ` | `isotope.question_generator.exceptions.BatchGenerationError` | دالة |
| `يسوتوب_لوديرس_أساس_لودير` | `isotope.loaders.base.Loader` | دالة |
| `يسوتوب_لوديرس_أساس_لودير_حمّل` | `isotope.loaders.base.Loader.load` | دالة |
| `يسوتوب_لوديرس_أساس_لودير_سوبورتس` | `isotope.loaders.base.Loader.supports` | دالة |
| `يسوتوب_لوديرس_بدفبلومبير_لودير_PDF_بلومبير_لودير` | `isotope.loaders.pdfplumber_loader.PDFPlumberLoader` | دالة |
| `يسوتوب_لوديرس_بدفبلومبير_لودير_PDF_بلومبير_لودير_حمّل` | `isotope.loaders.pdfplumber_loader.PDFPlumberLoader.load` | دالة |
| `يسوتوب_لوديرس_بدفبلومبير_لودير_PDF_بلومبير_لودير_سوبورتس` | `isotope.loaders.pdfplumber_loader.PDFPlumberLoader.supports` | دالة |
| `يسوتوب_لوديرس_بيبدف_لودير_بي_PDF_لودير` | `isotope.loaders.pypdf_loader.PyPDFLoader` | دالة |
| `يسوتوب_لوديرس_بيبدف_لودير_بي_PDF_لودير_حمّل` | `isotope.loaders.pypdf_loader.PyPDFLoader.load` | دالة |
| `يسوتوب_لوديرس_بيبدف_لودير_بي_PDF_لودير_سوبورتس` | `isotope.loaders.pypdf_loader.PyPDFLoader.supports` | دالة |
| `يسوتوب_لوديرس_ريجيستري_لودير_ريجيستري` | `isotope.loaders.registry.LoaderRegistry` | دالة |
| `يسوتوب_لوديرس_ريجيستري_لودير_ريجيستري_افتراضي` | `isotope.loaders.registry.LoaderRegistry.default` | دالة |
| `يسوتوب_لوديرس_ريجيستري_لودير_ريجيستري_جد_لودير` | `isotope.loaders.registry.LoaderRegistry.find_loader` | دالة |
| `يسوتوب_لوديرس_ريجيستري_لودير_ريجيستري_حمّل` | `isotope.loaders.registry.LoaderRegistry.load` | دالة |
| `يسوتوب_لوديرس_ريجيستري_لودير_ريجيستري_ريجيستير` | `isotope.loaders.registry.LoaderRegistry.register` | دالة |
| `يسوتوب_لوديرس_نص_نص_لودير` | `isotope.loaders.text.TextLoader` | دالة |
| `يسوتوب_لوديرس_نص_نص_لودير_حمّل` | `isotope.loaders.text.TextLoader.load` | دالة |
| `يسوتوب_لوديرس_نص_نص_لودير_سوبورتس` | `isotope.loaders.text.TextLoader.supports` | دالة |
| `يسوتوب_لوديرس_هتمل_HTML_لودير` | `isotope.loaders.html.HTMLLoader` | دالة |
| `يسوتوب_لوديرس_هتمل_HTML_لودير_حمّل` | `isotope.loaders.html.HTMLLoader.load` | دالة |
| `يسوتوب_لوديرس_هتمل_HTML_لودير_سوبورتس` | `isotope.loaders.html.HTMLLoader.supports` | دالة |
| `يسوتوب_موديلس_اتوم_اتوم` | `isotope.models.atom.Atom` | دالة |
| `يسوتوب_موديلس_ريسولتس_سيرتش_نتيجة` | `isotope.models.results.SearchResult` | دالة |
| `يسوتوب_موديلس_ريسولتس_كويري_ريسبونس` | `isotope.models.results.QueryResponse` | دالة |
| `يسوتوب_موديلس_كويستيون_كويستيون` | `isotope.models.question.Question` | دالة |
| `يسوتوب_موديلس_كويستيون_يمبيديد_كويستيون` | `isotope.models.question.EmbeddedQuestion` | دالة |
| `يسوتوب_موديلس_مقطع_مقطع` | `isotope.models.chunk.Chunk` | دالة |
| `يسوتوب_يسوتوب_يسوتوب` | `isotope.isotope.Isotope` | دالة |
| `يسوتوب_يسوتوب_يسوتوب_أغلق` | `isotope.isotope.Isotope.close` | دالة |
| `يسوتوب_يسوتوب_يسوتوب_احذف_ساورك` | `isotope.isotope.Isotope.delete_source` | دالة |
| `يسوتوب_يسوتوب_يسوتوب_ريتريفير` | `isotope.isotope.Isotope.retriever` | دالة |
| `يسوتوب_يسوتوب_يسوتوب_فروم_ستوريس` | `isotope.isotope.Isotope.from_stores` | دالة |
| `يسوتوب_يسوتوب_يسوتوب_ينجيست_ملف` | `isotope.isotope.Isotope.aingest_file` | دالة |
| `يسوتوب_يسوتوب_يسوتوب_ينجيست_ملف_2` | `isotope.isotope.Isotope.ingest_file` | دالة |
| `يسوتوب_يسوتوب_يسوتوب_ينجيستور` | `isotope.isotope.Isotope.ingestor` | دالة |
| `يسوتوب_يمبيدير_أساس_يمبيدير` | `isotope.embedder.base.Embedder` | دالة |
| `يسوتوب_يمبيدير_أساس_يمبيدير_يمبيد_تيكستس` | `isotope.embedder.base.Embedder.embed_texts` | دالة |
| `يسوتوب_يمبيدير_أساس_يمبيدير_يمبيد_كويستيون` | `isotope.embedder.base.Embedder.embed_question` | دالة |
| `يسوتوب_يمبيدير_أساس_يمبيدير_يمبيد_كويستيونس` | `isotope.embedder.base.Embedder.embed_questions` | دالة |
| `يسوتوب_يمبيدير_أساس_يمبيدير_يمبيد_نص` | `isotope.embedder.base.Embedder.embed_text` | دالة |
| `يسوتوب_يمبيدير_كلينت_كلينت_يمبيدير` | `isotope.embedder.client.ClientEmbedder` | دالة |
| `يسوتوب_يمبيدير_كلينت_كلينت_يمبيدير_يمبيد_تيكستس` | `isotope.embedder.client.ClientEmbedder.embed_texts` | دالة |
| `يسوتوب_يمبيدير_كلينت_كلينت_يمبيدير_يمبيد_كويستيون` | `isotope.embedder.client.ClientEmbedder.embed_question` | دالة |
| `يسوتوب_يمبيدير_كلينت_كلينت_يمبيدير_يمبيد_كويستيونس` | `isotope.embedder.client.ClientEmbedder.embed_questions` | دالة |
| `يسوتوب_يمبيدير_كلينت_كلينت_يمبيدير_يمبيد_نص` | `isotope.embedder.client.ClientEmbedder.embed_text` | دالة |
| `يسوتوب_ينجيستور_ينجيستور` | `isotope.ingestor.Ingestor` | دالة |
| `يسوتوب_ينجيستور_ينجيستور_ينجيست_تشونكس` | `isotope.ingestor.Ingestor.aingest_chunks` | دالة |
| `يسوتوب_ينجيستور_ينجيستور_ينجيست_تشونكس_2` | `isotope.ingestor.Ingestor.ingest_chunks` | دالة |
| `يسوتوب_اتوميزير_لم_افتراضي_برومبت` | `isotope.atomizer.llm.DEFAULT_PROMPT` | ثابت |
| `يسوتوب_ريتريفير_سينثيسيس_برومبت` | `isotope.retriever.SYNTHESIS_PROMPT` | ثابت |
| `يسوتوب_كلي_TYPE_تشيكينج` | `isotope.cli.TYPE_CHECKING` | ثابت |
| `يسوتوب_كلي_YAML_افيلابل` | `isotope.cli.YAML_AVAILABLE` | ثابت |
| `يسوتوب_كلي_افتراضي_DATA_DIR` | `isotope.cli.DEFAULT_DATA_DIR` | ثابت |
| `يسوتوب_كونفيجوراتيون_أساس_TYPE_تشيكينج` | `isotope.configuration.base.TYPE_CHECKING` | ثابت |
| `يسوتوب_كونفيجوراتيون_بروفيديرس_ليتيلم_TYPE_تشيكينج` | `isotope.configuration.providers.litellm.TYPE_CHECKING` | ثابت |
| `يسوتوب_كونفيجوراتيون_ستوراج_لوكال_TYPE_تشيكينج` | `isotope.configuration.storage.local.TYPE_CHECKING` | ثابت |
| `يسوتوب_كويستيون_جينيراتور_كلينت_افتراضي_برومبت` | `isotope.question_generator.client.DEFAULT_PROMPT` | ثابت |
| `يسوتوب_يسوتوب_TYPE_تشيكينج` | `isotope.isotope.TYPE_CHECKING` | ثابت |
