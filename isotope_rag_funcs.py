"""مولّد تلقائياً — مكتبة isotope_rag لـ APL.

مكتبة isotope للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية isotope، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ISOTOPE_RAG_FUNCS = {
    "يسوتوب_اتوميزير_أساس_اتوميزير": "isotope.atomizer.base.Atomizer",
    "يسوتوب_اتوميزير_أساس_اتوميزير_اتوميز": "isotope.atomizer.base.Atomizer.atomize",
    "يسوتوب_اتوميزير_سينتينك_سينتينك_اتوميزير": "isotope.atomizer.sentence.SentenceAtomizer",
    "يسوتوب_اتوميزير_سينتينك_سينتينك_اتوميزير_اتوميز": "isotope.atomizer.sentence.SentenceAtomizer.atomize",
    "يسوتوب_اتوميزير_لم_LLM_اتوميزير": "isotope.atomizer.llm.LLMAtomizer",
    "يسوتوب_اتوميزير_لم_LLM_اتوميزير_اتوميز": "isotope.atomizer.llm.LLMAtomizer.atomize",
    "يسوتوب_بروفيديرس_أساس_LLM_كلينت": "isotope.providers.base.LLMClient",
    "يسوتوب_بروفيديرس_أساس_LLM_كلينت_اكومبليت": "isotope.providers.base.LLMClient.acomplete",
    "يسوتوب_بروفيديرس_أساس_LLM_كلينت_كومبليت": "isotope.providers.base.LLMClient.complete",
    "يسوتوب_بروفيديرس_أساس_يمبيدينج_كلينت": "isotope.providers.base.EmbeddingClient",
    "يسوتوب_بروفيديرس_أساس_يمبيدينج_كلينت_يمبيد": "isotope.providers.base.EmbeddingClient.embed",
    "يسوتوب_بروفيديرس_تشات_موديلس": "isotope.providers.ChatModels",
    "يسوتوب_بروفيديرس_يمبيدينج_موديلس": "isotope.providers.EmbeddingModels",
    "يسوتوب_تشروما_يمبيديد_كويستيون_ستور": "isotope.ChromaEmbeddedQuestionStore",
    "يسوتوب_ريتريفير_ريتريفير": "isotope.retriever.Retriever",
    "يسوتوب_ريتريفير_ريتريفير_جلب_انسوير": "isotope.retriever.Retriever.get_answer",
    "يسوتوب_ريتريفير_ريتريفير_جلب_كونتيكست": "isotope.retriever.Retriever.get_context",
    "يسوتوب_ستوريس_أساس_اتوم_ستور": "isotope.stores.base.AtomStore",
    "يسوتوب_ستوريس_أساس_اتوم_ستور_احذف_حسب_مقطع_يدس": "isotope.stores.base.AtomStore.delete_by_chunk_ids",
    "يسوتوب_ستوريس_أساس_اتوم_ستور_بوت": "isotope.stores.base.AtomStore.put",
    "يسوتوب_ستوريس_أساس_اتوم_ستور_بوت_كثير": "isotope.stores.base.AtomStore.put_many",
    "يسوتوب_ستوريس_أساس_اتوم_ستور_جلب": "isotope.stores.base.AtomStore.get",
    "يسوتوب_ستوريس_أساس_اتوم_ستور_جلب_حسب_مقطع": "isotope.stores.base.AtomStore.get_by_chunk",
    "يسوتوب_ستوريس_أساس_اتوم_ستور_عدد_اتومس": "isotope.stores.base.AtomStore.count_atoms",
    "يسوتوب_ستوريس_أساس_اتوم_ستور_قائمة_مقطع_يدس": "isotope.stores.base.AtomStore.list_chunk_ids",
    "يسوتوب_ستوريس_أساس_ساورك_ريجيستري": "isotope.stores.base.SourceRegistry",
    "يسوتوب_ستوريس_أساس_ساورك_ريجيستري_احذف": "isotope.stores.base.SourceRegistry.delete",
    "يسوتوب_ستوريس_أساس_ساورك_ريجيستري_جلب_هاش": "isotope.stores.base.SourceRegistry.get_hash",
    "يسوتوب_ستوريس_أساس_ساورك_ريجيستري_ضبط_هاش": "isotope.stores.base.SourceRegistry.set_hash",
    "يسوتوب_ستوريس_أساس_ساورك_ريجيستري_قائمة_ساورسيس": "isotope.stores.base.SourceRegistry.list_sources",
    "يسوتوب_ستوريس_أساس_مقطع_ستور": "isotope.stores.base.ChunkStore",
    "يسوتوب_ستوريس_أساس_مقطع_ستور_احذف": "isotope.stores.base.ChunkStore.delete",
    "يسوتوب_ستوريس_أساس_مقطع_ستور_احذف_حسب_ساورك": "isotope.stores.base.ChunkStore.delete_by_source",
    "يسوتوب_ستوريس_أساس_مقطع_ستور_احذف_كثير": "isotope.stores.base.ChunkStore.delete_many",
    "يسوتوب_ستوريس_أساس_مقطع_ستور_بوت": "isotope.stores.base.ChunkStore.put",
    "يسوتوب_ستوريس_أساس_مقطع_ستور_بوت_كثير": "isotope.stores.base.ChunkStore.put_many",
    "يسوتوب_ستوريس_أساس_مقطع_ستور_جلب": "isotope.stores.base.ChunkStore.get",
    "يسوتوب_ستوريس_أساس_مقطع_ستور_جلب_حسب_ساورك": "isotope.stores.base.ChunkStore.get_by_source",
    "يسوتوب_ستوريس_أساس_مقطع_ستور_جلب_كثير": "isotope.stores.base.ChunkStore.get_many",
    "يسوتوب_ستوريس_أساس_مقطع_ستور_جلب_مقطع_يدس_حسب_ساورك": "isotope.stores.base.ChunkStore.get_chunk_ids_by_source",
    "يسوتوب_ستوريس_أساس_مقطع_ستور_عدد_تشونكس": "isotope.stores.base.ChunkStore.count_chunks",
    "يسوتوب_ستوريس_أساس_مقطع_ستور_قائمة_ساورسيس": "isotope.stores.base.ChunkStore.list_sources",
    "يسوتوب_ستوريس_أساس_يمبيديد_كويستيون_ستور": "isotope.stores.base.EmbeddedQuestionStore",
    "يسوتوب_ستوريس_أساس_يمبيديد_كويستيون_ستور_أضف": "isotope.stores.base.EmbeddedQuestionStore.add",
    "يسوتوب_ستوريس_أساس_يمبيديد_كويستيون_ستور_احذف_حسب_مقطع_يدس": "isotope.stores.base.EmbeddedQuestionStore.delete_by_chunk_ids",
    "يسوتوب_ستوريس_أساس_يمبيديد_كويستيون_ستور_سيرتش": "isotope.stores.base.EmbeddedQuestionStore.search",
    "يسوتوب_ستوريس_أساس_يمبيديد_كويستيون_ستور_عدد_كويستيونس": "isotope.stores.base.EmbeddedQuestionStore.count_questions",
    "يسوتوب_ستوريس_أساس_يمبيديد_كويستيون_ستور_قائمة_مقطع_يدس": "isotope.stores.base.EmbeddedQuestionStore.list_chunk_ids",
    "يسوتوب_ستوريس_ساورك_ريجيستري_SQ_ليت_ساورك_ريجيستري": "isotope.stores.source_registry.SQLiteSourceRegistry",
    "يسوتوب_ستوريس_ساورك_ريجيستري_SQ_ليت_ساورك_ريجيستري_احذف": "isotope.stores.source_registry.SQLiteSourceRegistry.delete",
    "يسوتوب_ستوريس_ساورك_ريجيستري_SQ_ليت_ساورك_ريجيستري_جلب_هاش": "isotope.stores.source_registry.SQLiteSourceRegistry.get_hash",
    "يسوتوب_ستوريس_ساورك_ريجيستري_SQ_ليت_ساورك_ريجيستري_ضبط_هاش": "isotope.stores.source_registry.SQLiteSourceRegistry.set_hash",
    "يسوتوب_ستوريس_ساورك_ريجيستري_SQ_ليت_ساورك_ريجيستري_قائمة_ساورسيس": "isotope.stores.source_registry.SQLiteSourceRegistry.list_sources",
    "يسوتوب_ستوريس_سقليت_اتوم_SQ_ليت_اتوم_ستور": "isotope.stores.sqlite_atom.SQLiteAtomStore",
    "يسوتوب_ستوريس_سقليت_اتوم_SQ_ليت_اتوم_ستور_احذف_حسب_مقطع_يدس": "isotope.stores.sqlite_atom.SQLiteAtomStore.delete_by_chunk_ids",
    "يسوتوب_ستوريس_سقليت_اتوم_SQ_ليت_اتوم_ستور_بوت": "isotope.stores.sqlite_atom.SQLiteAtomStore.put",
    "يسوتوب_ستوريس_سقليت_اتوم_SQ_ليت_اتوم_ستور_بوت_كثير": "isotope.stores.sqlite_atom.SQLiteAtomStore.put_many",
    "يسوتوب_ستوريس_سقليت_اتوم_SQ_ليت_اتوم_ستور_جلب": "isotope.stores.sqlite_atom.SQLiteAtomStore.get",
    "يسوتوب_ستوريس_سقليت_اتوم_SQ_ليت_اتوم_ستور_جلب_حسب_مقطع": "isotope.stores.sqlite_atom.SQLiteAtomStore.get_by_chunk",
    "يسوتوب_ستوريس_سقليت_اتوم_SQ_ليت_اتوم_ستور_عدد_اتومس": "isotope.stores.sqlite_atom.SQLiteAtomStore.count_atoms",
    "يسوتوب_ستوريس_سقليت_اتوم_SQ_ليت_اتوم_ستور_قائمة_مقطع_يدس": "isotope.stores.sqlite_atom.SQLiteAtomStore.list_chunk_ids",
    "يسوتوب_ستوريس_سقليت_مقطع_SQ_ليت_مقطع_ستور": "isotope.stores.sqlite_chunk.SQLiteChunkStore",
    "يسوتوب_ستوريس_سقليت_مقطع_SQ_ليت_مقطع_ستور_احذف": "isotope.stores.sqlite_chunk.SQLiteChunkStore.delete",
    "يسوتوب_ستوريس_سقليت_مقطع_SQ_ليت_مقطع_ستور_احذف_حسب_ساورك": "isotope.stores.sqlite_chunk.SQLiteChunkStore.delete_by_source",
    "يسوتوب_ستوريس_سقليت_مقطع_SQ_ليت_مقطع_ستور_احذف_كثير": "isotope.stores.sqlite_chunk.SQLiteChunkStore.delete_many",
    "يسوتوب_ستوريس_سقليت_مقطع_SQ_ليت_مقطع_ستور_بوت": "isotope.stores.sqlite_chunk.SQLiteChunkStore.put",
    "يسوتوب_ستوريس_سقليت_مقطع_SQ_ليت_مقطع_ستور_بوت_كثير": "isotope.stores.sqlite_chunk.SQLiteChunkStore.put_many",
    "يسوتوب_ستوريس_سقليت_مقطع_SQ_ليت_مقطع_ستور_جلب": "isotope.stores.sqlite_chunk.SQLiteChunkStore.get",
    "يسوتوب_ستوريس_سقليت_مقطع_SQ_ليت_مقطع_ستور_جلب_حسب_ساورك": "isotope.stores.sqlite_chunk.SQLiteChunkStore.get_by_source",
    "يسوتوب_ستوريس_سقليت_مقطع_SQ_ليت_مقطع_ستور_جلب_كثير": "isotope.stores.sqlite_chunk.SQLiteChunkStore.get_many",
    "يسوتوب_ستوريس_سقليت_مقطع_SQ_ليت_مقطع_ستور_جلب_مقطع_يدس_حسب_ساورك": "isotope.stores.sqlite_chunk.SQLiteChunkStore.get_chunk_ids_by_source",
    "يسوتوب_ستوريس_سقليت_مقطع_SQ_ليت_مقطع_ستور_عدد_تشونكس": "isotope.stores.sqlite_chunk.SQLiteChunkStore.count_chunks",
    "يسوتوب_ستوريس_سقليت_مقطع_SQ_ليت_مقطع_ستور_قائمة_ساورسيس": "isotope.stores.sqlite_chunk.SQLiteChunkStore.list_sources",
    "يسوتوب_سيتينجس_سيتينجس": "isotope.settings.Settings",
    "يسوتوب_كلي_إعداد": "isotope.cli.config",
    "يسوتوب_كلي_احذف": "isotope.cli.delete",
    "يسوتوب_كلي_جد_إعداد_ملف": "isotope.cli.find_config_file",
    "يسوتوب_كلي_جلب_ستوريس": "isotope.cli.get_stores",
    "يسوتوب_كلي_جلب_يسوتوب": "isotope.cli.get_isotope",
    "يسوتوب_كلي_حمّل_إعداد": "isotope.cli.load_config",
    "يسوتوب_كلي_ستاتوس": "isotope.cli.status",
    "يسوتوب_كلي_ستور_بوندل": "isotope.cli.StoreBundle",
    "يسوتوب_كلي_فيرسيون_رد_نداء": "isotope.cli.version_callback",
    "يسوتوب_كلي_قائمة_ساورسيس": "isotope.cli.list_sources",
    "يسوتوب_كلي_كويري": "isotope.cli.query",
    "يسوتوب_كلي_مين": "isotope.cli.main",
    "يسوتوب_كلي_يمبورت_كلاس": "isotope.cli.import_class",
    "يسوتوب_كلي_ينجيست": "isotope.cli.ingest",
    "يسوتوب_كلي_ينيت": "isotope.cli.init",
    "يسوتوب_كونفيجوراتيون_أساس_بروفيدير_إعداد": "isotope.configuration.base.ProviderConfig",
    "يسوتوب_كونفيجوراتيون_أساس_بروفيدير_إعداد_بويلد_اتوميزير": "isotope.configuration.base.ProviderConfig.build_atomizer",
    "يسوتوب_كونفيجوراتيون_أساس_بروفيدير_إعداد_بويلد_كويستيون_جينيراتور": "isotope.configuration.base.ProviderConfig.build_question_generator",
    "يسوتوب_كونفيجوراتيون_أساس_بروفيدير_إعداد_بويلد_لم_كلينت": "isotope.configuration.base.ProviderConfig.build_llm_client",
    "يسوتوب_كونفيجوراتيون_أساس_بروفيدير_إعداد_بويلد_يمبيدير": "isotope.configuration.base.ProviderConfig.build_embedder",
    "يسوتوب_كونفيجوراتيون_أساس_ستوراج_إعداد": "isotope.configuration.base.StorageConfig",
    "يسوتوب_كونفيجوراتيون_أساس_ستوراج_إعداد_بويلد_ستوريس": "isotope.configuration.base.StorageConfig.build_stores",
    "يسوتوب_كونفيجوراتيون_بروفيديرس_ليتيلم_ليت_LLM_بروفيدير": "isotope.configuration.providers.litellm.LiteLLMProvider",
    "يسوتوب_كونفيجوراتيون_بروفيديرس_ليتيلم_ليت_LLM_بروفيدير_بويلد_اتوميزير": "isotope.configuration.providers.litellm.LiteLLMProvider.build_atomizer",
    "يسوتوب_كونفيجوراتيون_بروفيديرس_ليتيلم_ليت_LLM_بروفيدير_بويلد_كويستيون_جينيراتور": "isotope.configuration.providers.litellm.LiteLLMProvider.build_question_generator",
    "يسوتوب_كونفيجوراتيون_بروفيديرس_ليتيلم_ليت_LLM_بروفيدير_بويلد_لم_كلينت": "isotope.configuration.providers.litellm.LiteLLMProvider.build_llm_client",
    "يسوتوب_كونفيجوراتيون_بروفيديرس_ليتيلم_ليت_LLM_بروفيدير_بويلد_يمبيدير": "isotope.configuration.providers.litellm.LiteLLMProvider.build_embedder",
    "يسوتوب_كونفيجوراتيون_ستوراج_لوكال_لوكال_ستوراج": "isotope.configuration.storage.local.LocalStorage",
    "يسوتوب_كونفيجوراتيون_ستوراج_لوكال_لوكال_ستوراج_بويلد_ستوريس": "isotope.configuration.storage.local.LocalStorage.build_stores",
    "يسوتوب_كويستيون_جينيراتور_أساس_كويستيون_جينيراتور": "isotope.question_generator.base.QuestionGenerator",
    "يسوتوب_كويستيون_جينيراتور_أساس_كويستيون_جينيراتور_اجينيرات": "isotope.question_generator.base.QuestionGenerator.agenerate",
    "يسوتوب_كويستيون_جينيراتور_أساس_كويستيون_جينيراتور_اجينيرات_باتش": "isotope.question_generator.base.QuestionGenerator.agenerate_batch",
    "يسوتوب_كويستيون_جينيراتور_أساس_كويستيون_جينيراتور_جينيرات": "isotope.question_generator.base.QuestionGenerator.generate",
    "يسوتوب_كويستيون_جينيراتور_ديفيرسيتي_صفّي_ديفيرسيتي_صفّي": "isotope.question_generator.diversity_filter.DiversityFilter",
    "يسوتوب_كويستيون_جينيراتور_ديفيرسيتي_صفّي_ديفيرسيتي_صفّي_صفّي": "isotope.question_generator.diversity_filter.DiversityFilter.filter",
    "يسوتوب_كويستيون_جينيراتور_ديفيرسيتي_صفّي_ديفيرسيتي_صفّي_صفّي_حسب_سكوب": "isotope.question_generator.diversity_filter.DiversityFilter.filter_by_scope",
    "يسوتوب_كويستيون_جينيراتور_كلينت_كلينت_كويستيون_جينيراتور": "isotope.question_generator.client.ClientQuestionGenerator",
    "يسوتوب_كويستيون_جينيراتور_كلينت_كلينت_كويستيون_جينيراتور_اجينيرات": "isotope.question_generator.client.ClientQuestionGenerator.agenerate",
    "يسوتوب_كويستيون_جينيراتور_كلينت_كلينت_كويستيون_جينيراتور_جينيرات": "isotope.question_generator.client.ClientQuestionGenerator.generate",
    "يسوتوب_كويستيون_جينيراتور_يكسيبتيونس_باتش_جينيراتيون_خطأ": "isotope.question_generator.exceptions.BatchGenerationError",
    "يسوتوب_لوديرس_أساس_لودير": "isotope.loaders.base.Loader",
    "يسوتوب_لوديرس_أساس_لودير_حمّل": "isotope.loaders.base.Loader.load",
    "يسوتوب_لوديرس_أساس_لودير_سوبورتس": "isotope.loaders.base.Loader.supports",
    "يسوتوب_لوديرس_بدفبلومبير_لودير_PDF_بلومبير_لودير": "isotope.loaders.pdfplumber_loader.PDFPlumberLoader",
    "يسوتوب_لوديرس_بدفبلومبير_لودير_PDF_بلومبير_لودير_حمّل": "isotope.loaders.pdfplumber_loader.PDFPlumberLoader.load",
    "يسوتوب_لوديرس_بدفبلومبير_لودير_PDF_بلومبير_لودير_سوبورتس": "isotope.loaders.pdfplumber_loader.PDFPlumberLoader.supports",
    "يسوتوب_لوديرس_بيبدف_لودير_بي_PDF_لودير": "isotope.loaders.pypdf_loader.PyPDFLoader",
    "يسوتوب_لوديرس_بيبدف_لودير_بي_PDF_لودير_حمّل": "isotope.loaders.pypdf_loader.PyPDFLoader.load",
    "يسوتوب_لوديرس_بيبدف_لودير_بي_PDF_لودير_سوبورتس": "isotope.loaders.pypdf_loader.PyPDFLoader.supports",
    "يسوتوب_لوديرس_ريجيستري_لودير_ريجيستري": "isotope.loaders.registry.LoaderRegistry",
    "يسوتوب_لوديرس_ريجيستري_لودير_ريجيستري_افتراضي": "isotope.loaders.registry.LoaderRegistry.default",
    "يسوتوب_لوديرس_ريجيستري_لودير_ريجيستري_جد_لودير": "isotope.loaders.registry.LoaderRegistry.find_loader",
    "يسوتوب_لوديرس_ريجيستري_لودير_ريجيستري_حمّل": "isotope.loaders.registry.LoaderRegistry.load",
    "يسوتوب_لوديرس_ريجيستري_لودير_ريجيستري_ريجيستير": "isotope.loaders.registry.LoaderRegistry.register",
    "يسوتوب_لوديرس_نص_نص_لودير": "isotope.loaders.text.TextLoader",
    "يسوتوب_لوديرس_نص_نص_لودير_حمّل": "isotope.loaders.text.TextLoader.load",
    "يسوتوب_لوديرس_نص_نص_لودير_سوبورتس": "isotope.loaders.text.TextLoader.supports",
    "يسوتوب_لوديرس_هتمل_HTML_لودير": "isotope.loaders.html.HTMLLoader",
    "يسوتوب_لوديرس_هتمل_HTML_لودير_حمّل": "isotope.loaders.html.HTMLLoader.load",
    "يسوتوب_لوديرس_هتمل_HTML_لودير_سوبورتس": "isotope.loaders.html.HTMLLoader.supports",
    "يسوتوب_موديلس_اتوم_اتوم": "isotope.models.atom.Atom",
    "يسوتوب_موديلس_ريسولتس_سيرتش_نتيجة": "isotope.models.results.SearchResult",
    "يسوتوب_موديلس_ريسولتس_كويري_ريسبونس": "isotope.models.results.QueryResponse",
    "يسوتوب_موديلس_كويستيون_كويستيون": "isotope.models.question.Question",
    "يسوتوب_موديلس_كويستيون_يمبيديد_كويستيون": "isotope.models.question.EmbeddedQuestion",
    "يسوتوب_موديلس_مقطع_مقطع": "isotope.models.chunk.Chunk",
    "يسوتوب_يسوتوب_يسوتوب": "isotope.isotope.Isotope",
    "يسوتوب_يسوتوب_يسوتوب_أغلق": "isotope.isotope.Isotope.close",
    "يسوتوب_يسوتوب_يسوتوب_احذف_ساورك": "isotope.isotope.Isotope.delete_source",
    "يسوتوب_يسوتوب_يسوتوب_ريتريفير": "isotope.isotope.Isotope.retriever",
    "يسوتوب_يسوتوب_يسوتوب_فروم_ستوريس": "isotope.isotope.Isotope.from_stores",
    "يسوتوب_يسوتوب_يسوتوب_ينجيست_ملف": "isotope.isotope.Isotope.aingest_file",
    "يسوتوب_يسوتوب_يسوتوب_ينجيست_ملف_2": "isotope.isotope.Isotope.ingest_file",
    "يسوتوب_يسوتوب_يسوتوب_ينجيستور": "isotope.isotope.Isotope.ingestor",
    "يسوتوب_يمبيدير_أساس_يمبيدير": "isotope.embedder.base.Embedder",
    "يسوتوب_يمبيدير_أساس_يمبيدير_يمبيد_تيكستس": "isotope.embedder.base.Embedder.embed_texts",
    "يسوتوب_يمبيدير_أساس_يمبيدير_يمبيد_كويستيون": "isotope.embedder.base.Embedder.embed_question",
    "يسوتوب_يمبيدير_أساس_يمبيدير_يمبيد_كويستيونس": "isotope.embedder.base.Embedder.embed_questions",
    "يسوتوب_يمبيدير_أساس_يمبيدير_يمبيد_نص": "isotope.embedder.base.Embedder.embed_text",
    "يسوتوب_يمبيدير_كلينت_كلينت_يمبيدير": "isotope.embedder.client.ClientEmbedder",
    "يسوتوب_يمبيدير_كلينت_كلينت_يمبيدير_يمبيد_تيكستس": "isotope.embedder.client.ClientEmbedder.embed_texts",
    "يسوتوب_يمبيدير_كلينت_كلينت_يمبيدير_يمبيد_كويستيون": "isotope.embedder.client.ClientEmbedder.embed_question",
    "يسوتوب_يمبيدير_كلينت_كلينت_يمبيدير_يمبيد_كويستيونس": "isotope.embedder.client.ClientEmbedder.embed_questions",
    "يسوتوب_يمبيدير_كلينت_كلينت_يمبيدير_يمبيد_نص": "isotope.embedder.client.ClientEmbedder.embed_text",
    "يسوتوب_ينجيستور_ينجيستور": "isotope.ingestor.Ingestor",
    "يسوتوب_ينجيستور_ينجيستور_ينجيست_تشونكس": "isotope.ingestor.Ingestor.aingest_chunks",
    "يسوتوب_ينجيستور_ينجيستور_ينجيست_تشونكس_2": "isotope.ingestor.Ingestor.ingest_chunks",
}

ISOTOPE_RAG_CONSTS = {
    "يسوتوب_اتوميزير_لم_افتراضي_برومبت": "isotope.atomizer.llm.DEFAULT_PROMPT",
    "يسوتوب_ريتريفير_سينثيسيس_برومبت": "isotope.retriever.SYNTHESIS_PROMPT",
    "يسوتوب_كلي_TYPE_تشيكينج": "isotope.cli.TYPE_CHECKING",
    "يسوتوب_كلي_YAML_افيلابل": "isotope.cli.YAML_AVAILABLE",
    "يسوتوب_كلي_افتراضي_DATA_DIR": "isotope.cli.DEFAULT_DATA_DIR",
    "يسوتوب_كونفيجوراتيون_أساس_TYPE_تشيكينج": "isotope.configuration.base.TYPE_CHECKING",
    "يسوتوب_كونفيجوراتيون_بروفيديرس_ليتيلم_TYPE_تشيكينج": "isotope.configuration.providers.litellm.TYPE_CHECKING",
    "يسوتوب_كونفيجوراتيون_ستوراج_لوكال_TYPE_تشيكينج": "isotope.configuration.storage.local.TYPE_CHECKING",
    "يسوتوب_كويستيون_جينيراتور_كلينت_افتراضي_برومبت": "isotope.question_generator.client.DEFAULT_PROMPT",
    "يسوتوب_يسوتوب_TYPE_تشيكينج": "isotope.isotope.TYPE_CHECKING",
}

IMPORT_MODULES = ['isotope', 'isotope.atomizer.base', 'isotope.atomizer.llm', 'isotope.atomizer.sentence', 'isotope.cli', 'isotope.configuration.base', 'isotope.configuration.providers.litellm', 'isotope.configuration.storage.local', 'isotope.embedder.base', 'isotope.embedder.client', 'isotope.ingestor', 'isotope.isotope', 'isotope.loaders.base', 'isotope.loaders.html', 'isotope.loaders.pdfplumber_loader', 'isotope.loaders.pypdf_loader', 'isotope.loaders.registry', 'isotope.loaders.text', 'isotope.models.atom', 'isotope.models.chunk', 'isotope.models.question', 'isotope.models.results', 'isotope.providers', 'isotope.providers.base', 'isotope.question_generator.base', 'isotope.question_generator.client', 'isotope.question_generator.diversity_filter', 'isotope.question_generator.exceptions', 'isotope.retriever', 'isotope.settings', 'isotope.stores.base', 'isotope.stores.source_registry', 'isotope.stores.sqlite_atom', 'isotope.stores.sqlite_chunk']
IMPORT_CHECK = r"(?<![\w.])(?:isotope)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ISOTOPE_RAG_HELP = [
    "# isotope_rag - مكتبة isotope للغة APL",
]

_ISOTOPE_RAG_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _isotope_rag_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ISOTOPE_RAG_CONSTS:
        return ISOTOPE_RAG_CONSTS[word]
    if word in ISOTOPE_RAG_FUNCS:
        return ISOTOPE_RAG_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ISOTOPE_RAG_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ISOTOPE_RAG_TOKEN.sub(_isotope_rag_replace, text)
