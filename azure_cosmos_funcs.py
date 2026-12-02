"""مولّد تلقائياً — مكتبة azure_cosmos لـ APL.

قاعدة كوزموس.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية azure.cosmos، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AZURE_COSMOS_FUNCS = {
    "أزور_كوزموس_كوسموس_اوث_جلب_اوثوريزاتيون_هيدير": "azure.cosmos.auth.GetAuthorizationHeader",
    "أزور_كوزموس_كوسموس_بيرميسيون_بيرميسيون": "azure.cosmos.permission.Permission",
    "أزور_كوزموس_كوسموس_داتاباس_داتاباس_بروكسي": "azure.cosmos.database.DatabaseProxy",
    "أزور_كوزموس_كوسموس_داتاباس_داتاباس_بروكسي_إنشاء_كونتينير": "azure.cosmos.database.DatabaseProxy.create_container",
    "أزور_كوزموس_كوسموس_داتاباس_داتاباس_بروكسي_إنشاء_كونتينير_يف_نوت_يكسيستس": "azure.cosmos.database.DatabaseProxy.create_container_if_not_exists",
    "أزور_كوزموس_كوسموس_داتاباس_داتاباس_بروكسي_إنشاء_وسير": "azure.cosmos.database.DatabaseProxy.create_user",
    "أزور_كوزموس_كوسموس_داتاباس_داتاباس_بروكسي_احذف_كونتينير": "azure.cosmos.database.DatabaseProxy.delete_container",
    "أزور_كوزموس_كوسموس_داتاباس_داتاباس_بروكسي_احذف_وسير": "azure.cosmos.database.DatabaseProxy.delete_user",
    "أزور_كوزموس_كوسموس_داتاباس_داتاباس_بروكسي_اقرأ": "azure.cosmos.database.DatabaseProxy.read",
    "أزور_كوزموس_كوسموس_داتاباس_داتاباس_بروكسي_اقرأ_وفير": "azure.cosmos.database.DatabaseProxy.read_offer",
    "أزور_كوزموس_كوسموس_داتاباس_داتاباس_بروكسي_جلب_ثراوغبوت": "azure.cosmos.database.DatabaseProxy.get_throughput",
    "أزور_كوزموس_كوسموس_داتاباس_داتاباس_بروكسي_جلب_كونتينير_كلينت": "azure.cosmos.database.DatabaseProxy.get_container_client",
    "أزور_كوزموس_كوسموس_داتاباس_داتاباس_بروكسي_جلب_وسير_كلينت": "azure.cosmos.database.DatabaseProxy.get_user_client",
    "أزور_كوزموس_كوسموس_داتاباس_داتاباس_بروكسي_ريبلاك_ثراوغبوت": "azure.cosmos.database.DatabaseProxy.replace_throughput",
    "أزور_كوزموس_كوسموس_داتاباس_داتاباس_بروكسي_ريبلاك_كونتينير": "azure.cosmos.database.DatabaseProxy.replace_container",
    "أزور_كوزموس_كوسموس_داتاباس_داتاباس_بروكسي_ريبلاك_وسير": "azure.cosmos.database.DatabaseProxy.replace_user",
    "أزور_كوزموس_كوسموس_داتاباس_داتاباس_بروكسي_قائمة_كونتينيرس": "azure.cosmos.database.DatabaseProxy.list_containers",
    "أزور_كوزموس_كوسموس_داتاباس_داتاباس_بروكسي_قائمة_وسيرس": "azure.cosmos.database.DatabaseProxy.list_users",
    "أزور_كوزموس_كوسموس_داتاباس_داتاباس_بروكسي_كويري_كونتينيرس": "azure.cosmos.database.DatabaseProxy.query_containers",
    "أزور_كوزموس_كوسموس_داتاباس_داتاباس_بروكسي_كويري_وسيرس": "azure.cosmos.database.DatabaseProxy.query_users",
    "أزور_كوزموس_كوسموس_داتاباس_داتاباس_بروكسي_وبسيرت_وسير": "azure.cosmos.database.DatabaseProxy.upsert_user",
    "أزور_كوزموس_كوسموس_دوكومينتس_SSL_كونفيجوراتيون": "azure.cosmos.documents.SSLConfiguration",
    "أزور_كوزموس_كوسموس_دوكومينتس_بروكسي_كونفيجوراتيون": "azure.cosmos.documents.ProxyConfiguration",
    "أزور_كوزموس_كوسموس_دوكومينتس_بيانات_نوع": "azure.cosmos.documents.DataType",
    "أزور_كوزموس_كوسموس_دوكومينتس_بيرميسيون_نمط": "azure.cosmos.documents.PermissionMode",
    "أزور_كوزموس_كوسموس_دوكومينتس_تريجير_نوع": "azure.cosmos.documents.TriggerType",
    "أزور_كوزموس_كوسموس_دوكومينتس_تريجير_وبيراتيون": "azure.cosmos.documents.TriggerOperation",
    "أزور_كوزموس_كوسموس_دوكومينتس_داتاباس_اكاونت": "azure.cosmos.documents.DatabaseAccount",
    "أزور_كوزموس_كوسموس_دوكومينتس_فهرس_كيند": "azure.cosmos.documents.IndexKind",
    "أزور_كوزموس_كوسموس_دوكومينتس_قسّم_كيند": "azure.cosmos.documents.PartitionKind",
    "أزور_كوزموس_كوسموس_دوكومينتس_كونسيستينسي_ليفيل": "azure.cosmos.documents.ConsistencyLevel",
    "أزور_كوزموس_كوسموس_دوكومينتس_كونيكتيون_بوليسي": "azure.cosmos.documents.ConnectionPolicy",
    "أزور_كوزموس_كوسموس_دوكومينتس_كونيكتيون_نمط": "azure.cosmos.documents.ConnectionMode",
    "أزور_كوزموس_كوسموس_دوكومينتس_وسير_كونسيستينسي_بوليسي": "azure.cosmos.documents.UserConsistencyPolicy",
    "أزور_كوزموس_كوسموس_دوكومينتس_ينديكسينج_ديريكتيف": "azure.cosmos.documents.IndexingDirective",
    "أزور_كوزموس_كوسموس_دوكومينتس_ينديكسينج_نمط": "azure.cosmos.documents.IndexingMode",
    "أزور_كوزموس_كوسموس_سكريبتس_سكريبت_نوع": "azure.cosmos.scripts.ScriptType",
    "أزور_كوزموس_كوسموس_سكريبتس_سكريبتس_بروكسي": "azure.cosmos.scripts.ScriptsProxy",
    "أزور_كوزموس_كوسموس_سكريبتس_سكريبتس_بروكسي_إنشاء_تريجير": "azure.cosmos.scripts.ScriptsProxy.create_trigger",
    "أزور_كوزموس_كوسموس_سكريبتس_سكريبتس_بروكسي_إنشاء_ستوريد_بروسيدور": "azure.cosmos.scripts.ScriptsProxy.create_stored_procedure",
    "أزور_كوزموس_كوسموس_سكريبتس_سكريبتس_بروكسي_إنشاء_وسير_ديفينيد_فونكتيون": "azure.cosmos.scripts.ScriptsProxy.create_user_defined_function",
    "أزور_كوزموس_كوسموس_سكريبتس_سكريبتس_بروكسي_احذف_تريجير": "azure.cosmos.scripts.ScriptsProxy.delete_trigger",
    "أزور_كوزموس_كوسموس_سكريبتس_سكريبتس_بروكسي_احذف_ستوريد_بروسيدور": "azure.cosmos.scripts.ScriptsProxy.delete_stored_procedure",
    "أزور_كوزموس_كوسموس_سكريبتس_سكريبتس_بروكسي_احذف_وسير_ديفينيد_فونكتيون": "azure.cosmos.scripts.ScriptsProxy.delete_user_defined_function",
    "أزور_كوزموس_كوسموس_سكريبتس_سكريبتس_بروكسي_جلب_تريجير": "azure.cosmos.scripts.ScriptsProxy.get_trigger",
    "أزور_كوزموس_كوسموس_سكريبتس_سكريبتس_بروكسي_جلب_ستوريد_بروسيدور": "azure.cosmos.scripts.ScriptsProxy.get_stored_procedure",
    "أزور_كوزموس_كوسموس_سكريبتس_سكريبتس_بروكسي_جلب_وسير_ديفينيد_فونكتيون": "azure.cosmos.scripts.ScriptsProxy.get_user_defined_function",
    "أزور_كوزموس_كوسموس_سكريبتس_سكريبتس_بروكسي_ريبلاك_تريجير": "azure.cosmos.scripts.ScriptsProxy.replace_trigger",
    "أزور_كوزموس_كوسموس_سكريبتس_سكريبتس_بروكسي_ريبلاك_ستوريد_بروسيدور": "azure.cosmos.scripts.ScriptsProxy.replace_stored_procedure",
    "أزور_كوزموس_كوسموس_سكريبتس_سكريبتس_بروكسي_ريبلاك_وسير_ديفينيد_فونكتيون": "azure.cosmos.scripts.ScriptsProxy.replace_user_defined_function",
    "أزور_كوزموس_كوسموس_سكريبتس_سكريبتس_بروكسي_قائمة_تريجيرس": "azure.cosmos.scripts.ScriptsProxy.list_triggers",
    "أزور_كوزموس_كوسموس_سكريبتس_سكريبتس_بروكسي_قائمة_ستوريد_بروسيدوريس": "azure.cosmos.scripts.ScriptsProxy.list_stored_procedures",
    "أزور_كوزموس_كوسموس_سكريبتس_سكريبتس_بروكسي_قائمة_وسير_ديفينيد_فونكتيونس": "azure.cosmos.scripts.ScriptsProxy.list_user_defined_functions",
    "أزور_كوزموس_كوسموس_سكريبتس_سكريبتس_بروكسي_كويري_تريجيرس": "azure.cosmos.scripts.ScriptsProxy.query_triggers",
    "أزور_كوزموس_كوسموس_سكريبتس_سكريبتس_بروكسي_كويري_ستوريد_بروسيدوريس": "azure.cosmos.scripts.ScriptsProxy.query_stored_procedures",
    "أزور_كوزموس_كوسموس_سكريبتس_سكريبتس_بروكسي_كويري_وسير_ديفينيد_فونكتيونس": "azure.cosmos.scripts.ScriptsProxy.query_user_defined_functions",
    "أزور_كوزموس_كوسموس_سكريبتس_سكريبتس_بروكسي_يكسيكوت_ستوريد_بروسيدور": "azure.cosmos.scripts.ScriptsProxy.execute_stored_procedure",
    "أزور_كوزموس_كوسموس_قسّم_مفتاح_قسّم_مفتاح": "azure.cosmos.partition_key.PartitionKey",
    "أزور_كوزموس_كوسموس_قسّم_مفتاح_لاشيء_قسّم_مفتاح_قيمة": "azure.cosmos.partition_key.NonePartitionKeyValue",
    "أزور_كوزموس_كوسموس_قسّم_مفتاح_نول_قسّم_مفتاح_قيمة": "azure.cosmos.partition_key.NullPartitionKeyValue",
    "أزور_كوزموس_كوسموس_كوسموس_كلينت_كوسموس_كلينت": "azure.cosmos.cosmos_client.CosmosClient",
    "أزور_كوزموس_كوسموس_كوسموس_كلينت_كوسموس_كلينت_أغلق": "azure.cosmos.cosmos_client.CosmosClient.close",
    "أزور_كوزموس_كوسموس_كوسموس_كلينت_كوسموس_كلينت_إنشاء_داتاباس": "azure.cosmos.cosmos_client.CosmosClient.create_database",
    "أزور_كوزموس_كوسموس_كوسموس_كلينت_كوسموس_كلينت_إنشاء_داتاباس_يف_نوت_يكسيستس": "azure.cosmos.cosmos_client.CosmosClient.create_database_if_not_exists",
    "أزور_كوزموس_كوسموس_كوسموس_كلينت_كوسموس_كلينت_احذف_داتاباس": "azure.cosmos.cosmos_client.CosmosClient.delete_database",
    "أزور_كوزموس_كوسموس_كوسموس_كلينت_كوسموس_كلينت_جلب_داتاباس_اكاونت": "azure.cosmos.cosmos_client.CosmosClient.get_database_account",
    "أزور_كوزموس_كوسموس_كوسموس_كلينت_كوسموس_كلينت_جلب_داتاباس_كلينت": "azure.cosmos.cosmos_client.CosmosClient.get_database_client",
    "أزور_كوزموس_كوسموس_كوسموس_كلينت_كوسموس_كلينت_فروم_كونيكتيون_نص": "azure.cosmos.cosmos_client.CosmosClient.from_connection_string",
    "أزور_كوزموس_كوسموس_كوسموس_كلينت_كوسموس_كلينت_قائمة_داتاباسيس": "azure.cosmos.cosmos_client.CosmosClient.list_databases",
    "أزور_كوزموس_كوسموس_كوسموس_كلينت_كوسموس_كلينت_كويري_داتاباسيس": "azure.cosmos.cosmos_client.CosmosClient.query_databases",
    "أزور_كوزموس_كوسموس_كونتينير_كونتينير_بروكسي": "azure.cosmos.container.ContainerProxy",
    "أزور_كوزموس_كوسموس_كونتينير_كونتينير_بروكسي_إنشاء_عنصر": "azure.cosmos.container.ContainerProxy.create_item",
    "أزور_كوزموس_كوسموس_كونتينير_كونتينير_بروكسي_احذف_عنصر": "azure.cosmos.container.ContainerProxy.delete_item",
    "أزور_كوزموس_كوسموس_كونتينير_كونتينير_بروكسي_احذف_كل_عناصر_حسب_قسّم_مفتاح": "azure.cosmos.container.ContainerProxy.delete_all_items_by_partition_key",
    "أزور_كوزموس_كوسموس_كونتينير_كونتينير_بروكسي_احذف_كونفليكت": "azure.cosmos.container.ContainerProxy.delete_conflict",
    "أزور_كوزموس_كوسموس_كونتينير_كونتينير_بروكسي_اقرأ": "azure.cosmos.container.ContainerProxy.read",
    "أزور_كوزموس_كوسموس_كونتينير_كونتينير_بروكسي_اقرأ_عناصر": "azure.cosmos.container.ContainerProxy.read_items",
    "أزور_كوزموس_كوسموس_كونتينير_كونتينير_بروكسي_اقرأ_عنصر": "azure.cosmos.container.ContainerProxy.read_item",
    "أزور_كوزموس_كوسموس_كونتينير_كونتينير_بروكسي_اقرأ_فيد_رانجيس": "azure.cosmos.container.ContainerProxy.read_feed_ranges",
    "أزور_كوزموس_كوسموس_كونتينير_كونتينير_بروكسي_اقرأ_كل_عناصر": "azure.cosmos.container.ContainerProxy.read_all_items",
    "أزور_كوزموس_كوسموس_كونتينير_كونتينير_بروكسي_اقرأ_وفير": "azure.cosmos.container.ContainerProxy.read_offer",
    "أزور_كوزموس_كوسموس_كونتينير_كونتينير_بروكسي_باتش_عنصر": "azure.cosmos.container.ContainerProxy.patch_item",
    "أزور_كوزموس_كوسموس_كونتينير_كونتينير_بروكسي_جلب_ثراوغبوت": "azure.cosmos.container.ContainerProxy.get_throughput",
    "أزور_كوزموس_كوسموس_كونتينير_كونتينير_بروكسي_جلب_كونفليكت": "azure.cosmos.container.ContainerProxy.get_conflict",
    "أزور_كوزموس_كوسموس_كونتينير_كونتينير_بروكسي_جلب_لاتيست_سيسيون_توكين": "azure.cosmos.container.ContainerProxy.get_latest_session_token",
    "أزور_كوزموس_كوسموس_كونتينير_كونتينير_بروكسي_ريبلاك_ثراوغبوت": "azure.cosmos.container.ContainerProxy.replace_throughput",
    "أزور_كوزموس_كوسموس_كونتينير_كونتينير_بروكسي_ريبلاك_عنصر": "azure.cosmos.container.ContainerProxy.replace_item",
    "أزور_كوزموس_كوسموس_كونتينير_كونتينير_بروكسي_سيمانتيك_ريرانك": "azure.cosmos.container.ContainerProxy.semantic_rerank",
    "أزور_كوزموس_كوسموس_كونتينير_كونتينير_بروكسي_فيد_مدى_فروم_قسّم_مفتاح": "azure.cosmos.container.ContainerProxy.feed_range_from_partition_key",
    "أزور_كوزموس_كوسموس_كونتينير_كونتينير_بروكسي_قائمة_كونفليكتس": "azure.cosmos.container.ContainerProxy.list_conflicts",
    "أزور_كوزموس_كوسموس_كونتينير_كونتينير_بروكسي_كويري_عناصر": "azure.cosmos.container.ContainerProxy.query_items",
    "أزور_كوزموس_كوسموس_كونتينير_كونتينير_بروكسي_كويري_عناصر_تشانج_فيد": "azure.cosmos.container.ContainerProxy.query_items_change_feed",
    "أزور_كوزموس_كوسموس_كونتينير_كونتينير_بروكسي_كويري_كونفليكتس": "azure.cosmos.container.ContainerProxy.query_conflicts",
    "أزور_كوزموس_كوسموس_كونتينير_كونتينير_بروكسي_هل_فيد_مدى_سوبسيت": "azure.cosmos.container.ContainerProxy.is_feed_range_subset",
    "أزور_كوزموس_كوسموس_كونتينير_كونتينير_بروكسي_وبسيرت_عنصر": "azure.cosmos.container.ContainerProxy.upsert_item",
    "أزور_كوزموس_كوسموس_كونتينير_كونتينير_بروكسي_يكسيكوت_عنصر_باتش": "azure.cosmos.container.ContainerProxy.execute_item_batch",
    "أزور_كوزموس_كوسموس_هتب_كونستانتس_SDK_سوبورتيد_كابابيليتيس": "azure.cosmos.http_constants.SDKSupportedCapabilities",
    "أزور_كوزموس_كوسموس_هتب_كونستانتس_ديليميتيرس": "azure.cosmos.http_constants.Delimiters",
    "أزور_كوزموس_كوسموس_هتب_كونستانتس_ريساورك_نوع": "azure.cosmos.http_constants.ResourceType",
    "أزور_كوزموس_كوسموس_هتب_كونستانتس_ريساورك_نوع_هل_كوليكتيون_تشيلد": "azure.cosmos.http_constants.ResourceType.IsCollectionChild",
    "أزور_كوزموس_كوسموس_هتب_كونستانتس_ستاتوس_كوديس": "azure.cosmos.http_constants.StatusCodes",
    "أزور_كوزموس_كوسموس_هتب_كونستانتس_سوب_ستاتوس_كوديس": "azure.cosmos.http_constants.SubStatusCodes",
    "أزور_كوزموس_كوسموس_هتب_كونستانتس_فيرسيونس": "azure.cosmos.http_constants.Versions",
    "أزور_كوزموس_كوسموس_هتب_كونستانتس_كوكي_هيديرس": "azure.cosmos.http_constants.CookieHeaders",
    "أزور_كوزموس_كوسموس_هتب_كونستانتس_كويري_سترينجس": "azure.cosmos.http_constants.QueryStrings",
    "أزور_كوزموس_كوسموس_هتب_كونستانتس_هتب_ستاتوس_ديسكريبتيونس": "azure.cosmos.http_constants.HttpStatusDescriptions",
    "أزور_كوزموس_كوسموس_هتب_كونستانتس_هتب_كونتيكست_بروبيرتيس": "azure.cosmos.http_constants.HttpContextProperties",
    "أزور_كوزموس_كوسموس_هتب_كونستانتس_هتب_ليستينير_خطأ_كوديس": "azure.cosmos.http_constants.HttpListenerErrorCodes",
    "أزور_كوزموس_كوسموس_هتب_كونستانتس_هتب_ميثودس": "azure.cosmos.http_constants.HttpMethods",
    "أزور_كوزموس_كوسموس_هتب_كونستانتس_هتب_هيدير_بريفيرينك_توكينس": "azure.cosmos.http_constants.HttpHeaderPreferenceTokens",
    "أزور_كوزموس_كوسموس_هتب_كونستانتس_هتب_هيديرس": "azure.cosmos.http_constants.HttpHeaders",
    "أزور_كوزموس_كوسموس_وسير_وسير_بروكسي": "azure.cosmos.user.UserProxy",
    "أزور_كوزموس_كوسموس_وسير_وسير_بروكسي_إنشاء_بيرميسيون": "azure.cosmos.user.UserProxy.create_permission",
    "أزور_كوزموس_كوسموس_وسير_وسير_بروكسي_احذف_بيرميسيون": "azure.cosmos.user.UserProxy.delete_permission",
    "أزور_كوزموس_كوسموس_وسير_وسير_بروكسي_اقرأ": "azure.cosmos.user.UserProxy.read",
    "أزور_كوزموس_كوسموس_وسير_وسير_بروكسي_جلب_بيرميسيون": "azure.cosmos.user.UserProxy.get_permission",
    "أزور_كوزموس_كوسموس_وسير_وسير_بروكسي_ريبلاك_بيرميسيون": "azure.cosmos.user.UserProxy.replace_permission",
    "أزور_كوزموس_كوسموس_وسير_وسير_بروكسي_قائمة_بيرميسيونس": "azure.cosmos.user.UserProxy.list_permissions",
    "أزور_كوزموس_كوسموس_وسير_وسير_بروكسي_كويري_بيرميسيونس": "azure.cosmos.user.UserProxy.query_permissions",
    "أزور_كوزموس_كوسموس_وسير_وسير_بروكسي_وبسيرت_بيرميسيون": "azure.cosmos.user.UserProxy.upsert_permission",
    "أزور_كوزموس_كوسموس_وفير_ثراوغبوت_بروبيرتيس": "azure.cosmos.offer.ThroughputProperties",
    "أزور_كوزموس_كوسموس_وفير_ثراوغبوت_بروبيرتيس_جلب_ريسبونس_هيديرس": "azure.cosmos.offer.ThroughputProperties.get_response_headers",
    "أزور_كوزموس_كوسموس_يكسيبتيونس_كوسموس_اكسيس_شرط_فيليد_خطأ": "azure.cosmos.exceptions.CosmosAccessConditionFailedError",
    "أزور_كوزموس_كوسموس_يكسيبتيونس_كوسموس_باتش_وبيراتيون_خطأ": "azure.cosmos.exceptions.CosmosBatchOperationError",
    "أزور_كوزموس_كوسموس_يكسيبتيونس_كوسموس_ريساورك_نوت_فاوند_خطأ": "azure.cosmos.exceptions.CosmosResourceNotFoundError",
    "أزور_كوزموس_كوسموس_يكسيبتيونس_كوسموس_ريساورك_يكسيستس_خطأ": "azure.cosmos.exceptions.CosmosResourceExistsError",
    "أزور_كوزموس_كوسموس_يكسيبتيونس_كوسموس_كلينت_مهلة_خطأ": "azure.cosmos.exceptions.CosmosClientTimeoutError",
    "أزور_كوزموس_كوسموس_يكسيبتيونس_كوسموس_هتب_ريسبونس_خطأ": "azure.cosmos.exceptions.CosmosHttpResponseError",
}

AZURE_COSMOS_CONSTS = {
    "أزور_كوزموس_كوسموس_دوكومينتس_TYPE_تشيكينج": "azure.cosmos.documents.TYPE_CHECKING",
    "أزور_كوزموس_كوسموس_فيرسيون": "azure.cosmos.VERSION",
    "أزور_كوزموس_كوسموس_كوسموس_كلينت_TYPE_تشيكينج": "azure.cosmos.cosmos_client.TYPE_CHECKING",
    "أزور_كوزموس_كوسموس_هتب_كونستانتس_SDK_سوبورتيد_كابابيليتيس_NONE": "azure.cosmos.http_constants.SDKSupportedCapabilities.NONE",
    "أزور_كوزموس_كوسموس_هتب_كونستانتس_SDK_سوبورتيد_كابابيليتيس_قسّم_MERGE": "azure.cosmos.http_constants.SDKSupportedCapabilities.PARTITION_MERGE",
    "أزور_كوزموس_كوسموس_هتب_كونستانتس_ستاتوس_كوديس_BAD_ريكويست": "azure.cosmos.http_constants.StatusCodes.BAD_REQUEST",
    "أزور_كوزموس_كوسموس_هتب_كونستانتس_ستاتوس_كوديس_GONE": "azure.cosmos.http_constants.StatusCodes.GONE",
    "أزور_كوزموس_كوسموس_هتب_كونستانتس_ستاتوس_كوديس_NOT_FOUND": "azure.cosmos.http_constants.StatusCodes.NOT_FOUND",
    "أزور_كوزموس_كوسموس_هتب_كونستانتس_ستاتوس_كوديس_NOT_موديفيد": "azure.cosmos.http_constants.StatusCodes.NOT_MODIFIED",
    "أزور_كوزموس_كوسموس_هتب_كونستانتس_ستاتوس_كوديس_NO_كونتينت": "azure.cosmos.http_constants.StatusCodes.NO_CONTENT",
    "أزور_كوزموس_كوسموس_هتب_كونستانتس_ستاتوس_كوديس_OK": "azure.cosmos.http_constants.StatusCodes.OK",
    "أزور_كوزموس_كوسموس_هتب_كونستانتس_ستاتوس_كوديس_RETRY_WITH": "azure.cosmos.http_constants.StatusCodes.RETRY_WITH",
    "أزور_كوزموس_كوسموس_هتب_كونستانتس_ستاتوس_كوديس_TOO_MANY_ريكويستس": "azure.cosmos.http_constants.StatusCodes.TOO_MANY_REQUESTS",
    "أزور_كوزموس_كوسموس_هتب_كونستانتس_ستاتوس_كوديس_اكسيبتيد": "azure.cosmos.http_constants.StatusCodes.ACCEPTED",
    "أزور_كوزموس_كوسموس_هتب_كونستانتس_ستاتوس_كوديس_بريكونديتيون_فيليد": "azure.cosmos.http_constants.StatusCodes.PRECONDITION_FAILED",
    "أزور_كوزموس_كوسموس_هتب_كونستانتس_ستاتوس_كوديس_ريكويست_مهلة": "azure.cosmos.http_constants.StatusCodes.REQUEST_TIMEOUT",
    "أزور_كوزموس_كوسموس_هتب_كونستانتس_ستاتوس_كوديس_ريكويست_ينتيتي_TOO_LARGE": "azure.cosmos.http_constants.StatusCodes.REQUEST_ENTITY_TOO_LARGE",
    "أزور_كوزموس_كوسموس_هتب_كونستانتس_ستاتوس_كوديس_سيرفيك_ونافيلابل": "azure.cosmos.http_constants.StatusCodes.SERVICE_UNAVAILABLE",
    "أزور_كوزموس_كوسموس_هتب_كونستانتس_ستاتوس_كوديس_فوربيدين": "azure.cosmos.http_constants.StatusCodes.FORBIDDEN",
    "أزور_كوزموس_كوسموس_هتب_كونستانتس_ستاتوس_كوديس_فيليد_ديبيندينسي": "azure.cosmos.http_constants.StatusCodes.FAILED_DEPENDENCY",
    "أزور_كوزموس_كوسموس_هتب_كونستانتس_ستاتوس_كوديس_كريتيد": "azure.cosmos.http_constants.StatusCodes.CREATED",
    "أزور_كوزموس_كوسموس_هتب_كونستانتس_ستاتوس_كوديس_كونفليكت": "azure.cosmos.http_constants.StatusCodes.CONFLICT",
    "أزور_كوزموس_كوسموس_هتب_كونستانتس_ستاتوس_كوديس_ميثود_NOT_الويد": "azure.cosmos.http_constants.StatusCodes.METHOD_NOT_ALLOWED",
    "أزور_كوزموس_كوسموس_هتب_كونستانتس_ستاتوس_كوديس_وبيراتيون_باوسيد": "azure.cosmos.http_constants.StatusCodes.OPERATION_PAUSED",
    "أزور_كوزموس_كوسموس_هتب_كونستانتس_ستاتوس_كوديس_وبيراتيون_كانسيليد": "azure.cosmos.http_constants.StatusCodes.OPERATION_CANCELLED",
    "أزور_كوزموس_كوسموس_هتب_كونستانتس_ستاتوس_كوديس_وناوثوريزيد": "azure.cosmos.http_constants.StatusCodes.UNAUTHORIZED",
    "أزور_كوزموس_كوسموس_هتب_كونستانتس_ستاتوس_كوديس_ينتيرنال_سيرفير_ERROR": "azure.cosmos.http_constants.StatusCodes.INTERNAL_SERVER_ERROR",
    "أزور_كوزموس_كوسموس_هتب_كونستانتس_سوب_ستاتوس_كوديس_AAD_ريكويست_NOT_اوثوريزيد": "azure.cosmos.http_constants.SubStatusCodes.AAD_REQUEST_NOT_AUTHORIZED",
    "أزور_كوزموس_كوسموس_هتب_كونستانتس_سوب_ستاتوس_كوديس_CROSS_قسّم_QUERY_NOT_سيرفابل": "azure.cosmos.http_constants.SubStatusCodes.CROSS_PARTITION_QUERY_NOT_SERVABLE",
    "أزور_كوزموس_كوسموس_هتب_كونستانتس_سوب_ستاتوس_كوديس_NAME_CACHE_IS_STALE": "azure.cosmos.http_constants.SubStatusCodes.NAME_CACHE_IS_STALE",
    "أزور_كوزموس_كوسموس_هتب_كونستانتس_سوب_ستاتوس_كوديس_OWNER_ريساورك_NOT_FOUND": "azure.cosmos.http_constants.SubStatusCodes.OWNER_RESOURCE_NOT_FOUND",
    "أزور_كوزموس_كوسموس_هتب_كونستانتس_سوب_ستاتوس_كوديس_READ_سيسيون_نوتافيلابل": "azure.cosmos.http_constants.SubStatusCodes.READ_SESSION_NOTAVAILABLE",
    "أزور_كوزموس_كوسموس_هتب_كونستانتس_سوب_ستاتوس_كوديس_WRITE_فوربيدين": "azure.cosmos.http_constants.SubStatusCodes.WRITE_FORBIDDEN",
    "أزور_كوزموس_كوسموس_هتب_كونستانتس_سوب_ستاتوس_كوديس_بروفيسيون_LIMIT_ريتشيد": "azure.cosmos.http_constants.SubStatusCodes.PROVISION_LIMIT_REACHED",
    "أزور_كوزموس_كوسموس_هتب_كونستانتس_سوب_ستاتوس_كوديس_ثراوغبوت_OFFER_NOT_FOUND": "azure.cosmos.http_constants.SubStatusCodes.THROUGHPUT_OFFER_NOT_FOUND",
    "أزور_كوزموس_كوسموس_هتب_كونستانتس_سوب_ستاتوس_كوديس_داتاباس_اكاونت_NOT_FOUND": "azure.cosmos.http_constants.SubStatusCodes.DATABASE_ACCOUNT_NOT_FOUND",
    "أزور_كوزموس_كوسموس_هتب_كونستانتس_سوب_ستاتوس_كوديس_راوتينج_MAP_سنابشوت_ينكونسيستينت": "azure.cosmos.http_constants.SubStatusCodes.ROUTING_MAP_SNAPSHOT_INCONSISTENT",
    "أزور_كوزموس_كوسموس_هتب_كونستانتس_سوب_ستاتوس_كوديس_ريدوندانت_كوليكتيون_PUT": "azure.cosmos.http_constants.SubStatusCodes.REDUNDANT_COLLECTION_PUT",
    "أزور_كوزموس_كوسموس_هتب_كونستانتس_سوب_ستاتوس_كوديس_شاريد_ثراوغبوت_OFFER_GROW_NOT_نيديد": "azure.cosmos.http_constants.SubStatusCodes.SHARED_THROUGHPUT_OFFER_GROW_NOT_NEEDED",
    "أزور_كوزموس_كوسموس_هتب_كونستانتس_سوب_ستاتوس_كوديس_شاريد_ثراوغبوت_داتاباس_QUOTA_يكسيديد": "azure.cosmos.http_constants.SubStatusCodes.SHARED_THROUGHPUT_DATABASE_QUOTA_EXCEEDED",
    "أزور_كوزموس_كوسموس_هتب_كونستانتس_سوب_ستاتوس_كوديس_قسّم_KEY_RANGE_GONE": "azure.cosmos.http_constants.SubStatusCodes.PARTITION_KEY_RANGE_GONE",
    "أزور_كوزموس_كوسموس_هتب_كونستانتس_سوب_ستاتوس_كوديس_قسّم_KEY_ميسماتش": "azure.cosmos.http_constants.SubStatusCodes.PARTITION_KEY_MISMATCH",
    "أزور_كوزموس_كوسموس_هتب_كونستانتس_سوب_ستاتوس_كوديس_كوليكتيون_RID_ميسماتش": "azure.cosmos.http_constants.SubStatusCodes.COLLECTION_RID_MISMATCH",
    "أزور_كوزموس_كوسموس_هتب_كونستانتس_سوب_ستاتوس_كوديس_كومبليتينج_SPLIT": "azure.cosmos.http_constants.SubStatusCodes.COMPLETING_SPLIT",
    "أزور_كوزموس_كوسموس_هتب_كونستانتس_سوب_ستاتوس_كوديس_كومبليتينج_قسّم_ميجراتيون": "azure.cosmos.http_constants.SubStatusCodes.COMPLETING_PARTITION_MIGRATION",
    "أزور_كوزموس_كوسموس_هتب_كونستانتس_سوب_ستاتوس_كوديس_كونتينير_إنشاء_IN_بروجريس": "azure.cosmos.http_constants.SubStatusCodes.CONTAINER_CREATE_IN_PROGRESS",
    "أزور_كوزموس_كوسموس_هتب_كونستانتس_سوب_ستاتوس_كوديس_كونفليكت_WITH_كونترول_PLANE": "azure.cosmos.http_constants.SubStatusCodes.CONFLICT_WITH_CONTROL_PLANE",
    "أزور_كوزموس_كوسموس_هتب_كونستانتس_سوب_ستاتوس_كوديس_ونكنون": "azure.cosmos.http_constants.SubStatusCodes.UNKNOWN",
    "أزور_كوزموس_كوسموس_هتب_كونستانتس_سوب_ستاتوس_كوديس_ينسوفيسينت_بيندابل_بارتيتيونس": "azure.cosmos.http_constants.SubStatusCodes.INSUFFICIENT_BINDABLE_PARTITIONS",
    "أزور_كوزموس_كوسموس_هتب_كونستانتس_هتب_ستاتوس_ديسكريبتيونس_OK": "azure.cosmos.http_constants.HttpStatusDescriptions.OK",
    "أزور_كوزموس_كوسموس_هتب_كونستانتس_هتب_ليستينير_خطأ_كوديس_ERROR_كونيكتيون_ينفاليد": "azure.cosmos.http_constants.HttpListenerErrorCodes.ERROR_CONNECTION_INVALID",
    "أزور_كوزموس_كوسموس_هتب_كونستانتس_هتب_ليستينير_خطأ_كوديس_ERROR_وبيراتيون_ابورتيد": "azure.cosmos.http_constants.HttpListenerErrorCodes.ERROR_OPERATION_ABORTED",
    "أزور_كوزموس_كوسموس_هتب_كونستانتس_هتب_هيديرس_AIM": "azure.cosmos.http_constants.HttpHeaders.AIM",
    "أزور_كوزموس_كوسموس_هتب_كونستانتس_هتب_هيديرس_LSN": "azure.cosmos.http_constants.HttpHeaders.LSN",
    "أزور_كوزموس_كوسموس_وفير_TYPE_تشيكينج": "azure.cosmos.offer.TYPE_CHECKING",
}

IMPORT_MODULES = ['azure.cosmos', 'azure.cosmos.auth', 'azure.cosmos.container', 'azure.cosmos.cosmos_client', 'azure.cosmos.database', 'azure.cosmos.documents', 'azure.cosmos.exceptions', 'azure.cosmos.http_constants', 'azure.cosmos.offer', 'azure.cosmos.partition_key', 'azure.cosmos.permission', 'azure.cosmos.scripts', 'azure.cosmos.user']
IMPORT_CHECK = r"(?<![\w.])(?:azure.cosmos)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AZURE_COSMOS_HELP = [
    "# azure_cosmos - قاعدة كوزموس",
]

_AZURE_COSMOS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _azure_cosmos_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AZURE_COSMOS_CONSTS:
        return AZURE_COSMOS_CONSTS[word]
    if word in AZURE_COSMOS_FUNCS:
        return AZURE_COSMOS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AZURE_COSMOS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AZURE_COSMOS_TOKEN.sub(_azure_cosmos_replace, text)
