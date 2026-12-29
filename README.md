Last updated: 2026-12-02

# مكتبة azure_cosmos للغة APL

قاعدة كوزموس. كلمات عربية للغة APL تلف حزمة Python الحقيقية `azure.cosmos`.

## التثبيت

```
عمار مكتبة تحميل azure_cosmos
```

أو من داخل مشروعك:

```apl
استورد azure.cosmos
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `azure.cosmos`، فلازم تكون متسطبة:

```
pip install azure-cosmos
```

## الكلمات اللي بتضيفها

**183 عنصراً عربياً** (الدوال: 128، الثوابت: 55).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `أزور_كوزموس_كوسموس_اوث_جلب_اوثوريزاتيون_هيدير` | `azure.cosmos.auth.GetAuthorizationHeader` | دالة |
| `أزور_كوزموس_كوسموس_بيرميسيون_بيرميسيون` | `azure.cosmos.permission.Permission` | دالة |
| `أزور_كوزموس_كوسموس_داتاباس_داتاباس_بروكسي` | `azure.cosmos.database.DatabaseProxy` | دالة |
| `أزور_كوزموس_كوسموس_داتاباس_داتاباس_بروكسي_إنشاء_كونتينير` | `azure.cosmos.database.DatabaseProxy.create_container` | دالة |
| `أزور_كوزموس_كوسموس_داتاباس_داتاباس_بروكسي_إنشاء_كونتينير_يف_نوت_يكسيستس` | `azure.cosmos.database.DatabaseProxy.create_container_if_not_exists` | دالة |
| `أزور_كوزموس_كوسموس_داتاباس_داتاباس_بروكسي_إنشاء_وسير` | `azure.cosmos.database.DatabaseProxy.create_user` | دالة |
| `أزور_كوزموس_كوسموس_داتاباس_داتاباس_بروكسي_احذف_كونتينير` | `azure.cosmos.database.DatabaseProxy.delete_container` | دالة |
| `أزور_كوزموس_كوسموس_داتاباس_داتاباس_بروكسي_احذف_وسير` | `azure.cosmos.database.DatabaseProxy.delete_user` | دالة |
| `أزور_كوزموس_كوسموس_داتاباس_داتاباس_بروكسي_اقرأ` | `azure.cosmos.database.DatabaseProxy.read` | دالة |
| `أزور_كوزموس_كوسموس_داتاباس_داتاباس_بروكسي_اقرأ_وفير` | `azure.cosmos.database.DatabaseProxy.read_offer` | دالة |
| `أزور_كوزموس_كوسموس_داتاباس_داتاباس_بروكسي_جلب_ثراوغبوت` | `azure.cosmos.database.DatabaseProxy.get_throughput` | دالة |
| `أزور_كوزموس_كوسموس_داتاباس_داتاباس_بروكسي_جلب_كونتينير_كلينت` | `azure.cosmos.database.DatabaseProxy.get_container_client` | دالة |
| `أزور_كوزموس_كوسموس_داتاباس_داتاباس_بروكسي_جلب_وسير_كلينت` | `azure.cosmos.database.DatabaseProxy.get_user_client` | دالة |
| `أزور_كوزموس_كوسموس_داتاباس_داتاباس_بروكسي_ريبلاك_ثراوغبوت` | `azure.cosmos.database.DatabaseProxy.replace_throughput` | دالة |
| `أزور_كوزموس_كوسموس_داتاباس_داتاباس_بروكسي_ريبلاك_كونتينير` | `azure.cosmos.database.DatabaseProxy.replace_container` | دالة |
| `أزور_كوزموس_كوسموس_داتاباس_داتاباس_بروكسي_ريبلاك_وسير` | `azure.cosmos.database.DatabaseProxy.replace_user` | دالة |
| `أزور_كوزموس_كوسموس_داتاباس_داتاباس_بروكسي_قائمة_كونتينيرس` | `azure.cosmos.database.DatabaseProxy.list_containers` | دالة |
| `أزور_كوزموس_كوسموس_داتاباس_داتاباس_بروكسي_قائمة_وسيرس` | `azure.cosmos.database.DatabaseProxy.list_users` | دالة |
| `أزور_كوزموس_كوسموس_داتاباس_داتاباس_بروكسي_كويري_كونتينيرس` | `azure.cosmos.database.DatabaseProxy.query_containers` | دالة |
| `أزور_كوزموس_كوسموس_داتاباس_داتاباس_بروكسي_كويري_وسيرس` | `azure.cosmos.database.DatabaseProxy.query_users` | دالة |
| `أزور_كوزموس_كوسموس_داتاباس_داتاباس_بروكسي_وبسيرت_وسير` | `azure.cosmos.database.DatabaseProxy.upsert_user` | دالة |
| `أزور_كوزموس_كوسموس_دوكومينتس_SSL_كونفيجوراتيون` | `azure.cosmos.documents.SSLConfiguration` | دالة |
| `أزور_كوزموس_كوسموس_دوكومينتس_بروكسي_كونفيجوراتيون` | `azure.cosmos.documents.ProxyConfiguration` | دالة |
| `أزور_كوزموس_كوسموس_دوكومينتس_بيانات_نوع` | `azure.cosmos.documents.DataType` | دالة |
| `أزور_كوزموس_كوسموس_دوكومينتس_بيرميسيون_نمط` | `azure.cosmos.documents.PermissionMode` | دالة |
| `أزور_كوزموس_كوسموس_دوكومينتس_تريجير_نوع` | `azure.cosmos.documents.TriggerType` | دالة |
| `أزور_كوزموس_كوسموس_دوكومينتس_تريجير_وبيراتيون` | `azure.cosmos.documents.TriggerOperation` | دالة |
| `أزور_كوزموس_كوسموس_دوكومينتس_داتاباس_اكاونت` | `azure.cosmos.documents.DatabaseAccount` | دالة |
| `أزور_كوزموس_كوسموس_دوكومينتس_فهرس_كيند` | `azure.cosmos.documents.IndexKind` | دالة |
| `أزور_كوزموس_كوسموس_دوكومينتس_قسّم_كيند` | `azure.cosmos.documents.PartitionKind` | دالة |
| `أزور_كوزموس_كوسموس_دوكومينتس_كونسيستينسي_ليفيل` | `azure.cosmos.documents.ConsistencyLevel` | دالة |
| `أزور_كوزموس_كوسموس_دوكومينتس_كونيكتيون_بوليسي` | `azure.cosmos.documents.ConnectionPolicy` | دالة |
| `أزور_كوزموس_كوسموس_دوكومينتس_كونيكتيون_نمط` | `azure.cosmos.documents.ConnectionMode` | دالة |
| `أزور_كوزموس_كوسموس_دوكومينتس_وسير_كونسيستينسي_بوليسي` | `azure.cosmos.documents.UserConsistencyPolicy` | دالة |
| `أزور_كوزموس_كوسموس_دوكومينتس_ينديكسينج_ديريكتيف` | `azure.cosmos.documents.IndexingDirective` | دالة |
| `أزور_كوزموس_كوسموس_دوكومينتس_ينديكسينج_نمط` | `azure.cosmos.documents.IndexingMode` | دالة |
| `أزور_كوزموس_كوسموس_سكريبتس_سكريبت_نوع` | `azure.cosmos.scripts.ScriptType` | دالة |
| `أزور_كوزموس_كوسموس_سكريبتس_سكريبتس_بروكسي` | `azure.cosmos.scripts.ScriptsProxy` | دالة |
| `أزور_كوزموس_كوسموس_سكريبتس_سكريبتس_بروكسي_إنشاء_تريجير` | `azure.cosmos.scripts.ScriptsProxy.create_trigger` | دالة |
| `أزور_كوزموس_كوسموس_سكريبتس_سكريبتس_بروكسي_إنشاء_ستوريد_بروسيدور` | `azure.cosmos.scripts.ScriptsProxy.create_stored_procedure` | دالة |
| `أزور_كوزموس_كوسموس_سكريبتس_سكريبتس_بروكسي_إنشاء_وسير_ديفينيد_فونكتيون` | `azure.cosmos.scripts.ScriptsProxy.create_user_defined_function` | دالة |
| `أزور_كوزموس_كوسموس_سكريبتس_سكريبتس_بروكسي_احذف_تريجير` | `azure.cosmos.scripts.ScriptsProxy.delete_trigger` | دالة |
| `أزور_كوزموس_كوسموس_سكريبتس_سكريبتس_بروكسي_احذف_ستوريد_بروسيدور` | `azure.cosmos.scripts.ScriptsProxy.delete_stored_procedure` | دالة |
| `أزور_كوزموس_كوسموس_سكريبتس_سكريبتس_بروكسي_احذف_وسير_ديفينيد_فونكتيون` | `azure.cosmos.scripts.ScriptsProxy.delete_user_defined_function` | دالة |
| `أزور_كوزموس_كوسموس_سكريبتس_سكريبتس_بروكسي_جلب_تريجير` | `azure.cosmos.scripts.ScriptsProxy.get_trigger` | دالة |
| `أزور_كوزموس_كوسموس_سكريبتس_سكريبتس_بروكسي_جلب_ستوريد_بروسيدور` | `azure.cosmos.scripts.ScriptsProxy.get_stored_procedure` | دالة |
| `أزور_كوزموس_كوسموس_سكريبتس_سكريبتس_بروكسي_جلب_وسير_ديفينيد_فونكتيون` | `azure.cosmos.scripts.ScriptsProxy.get_user_defined_function` | دالة |
| `أزور_كوزموس_كوسموس_سكريبتس_سكريبتس_بروكسي_ريبلاك_تريجير` | `azure.cosmos.scripts.ScriptsProxy.replace_trigger` | دالة |
| `أزور_كوزموس_كوسموس_سكريبتس_سكريبتس_بروكسي_ريبلاك_ستوريد_بروسيدور` | `azure.cosmos.scripts.ScriptsProxy.replace_stored_procedure` | دالة |
| `أزور_كوزموس_كوسموس_سكريبتس_سكريبتس_بروكسي_ريبلاك_وسير_ديفينيد_فونكتيون` | `azure.cosmos.scripts.ScriptsProxy.replace_user_defined_function` | دالة |
| `أزور_كوزموس_كوسموس_سكريبتس_سكريبتس_بروكسي_قائمة_تريجيرس` | `azure.cosmos.scripts.ScriptsProxy.list_triggers` | دالة |
| `أزور_كوزموس_كوسموس_سكريبتس_سكريبتس_بروكسي_قائمة_ستوريد_بروسيدوريس` | `azure.cosmos.scripts.ScriptsProxy.list_stored_procedures` | دالة |
| `أزور_كوزموس_كوسموس_سكريبتس_سكريبتس_بروكسي_قائمة_وسير_ديفينيد_فونكتيونس` | `azure.cosmos.scripts.ScriptsProxy.list_user_defined_functions` | دالة |
| `أزور_كوزموس_كوسموس_سكريبتس_سكريبتس_بروكسي_كويري_تريجيرس` | `azure.cosmos.scripts.ScriptsProxy.query_triggers` | دالة |
| `أزور_كوزموس_كوسموس_سكريبتس_سكريبتس_بروكسي_كويري_ستوريد_بروسيدوريس` | `azure.cosmos.scripts.ScriptsProxy.query_stored_procedures` | دالة |
| `أزور_كوزموس_كوسموس_سكريبتس_سكريبتس_بروكسي_كويري_وسير_ديفينيد_فونكتيونس` | `azure.cosmos.scripts.ScriptsProxy.query_user_defined_functions` | دالة |
| `أزور_كوزموس_كوسموس_سكريبتس_سكريبتس_بروكسي_يكسيكوت_ستوريد_بروسيدور` | `azure.cosmos.scripts.ScriptsProxy.execute_stored_procedure` | دالة |
| `أزور_كوزموس_كوسموس_قسّم_مفتاح_قسّم_مفتاح` | `azure.cosmos.partition_key.PartitionKey` | دالة |
| `أزور_كوزموس_كوسموس_قسّم_مفتاح_لاشيء_قسّم_مفتاح_قيمة` | `azure.cosmos.partition_key.NonePartitionKeyValue` | دالة |
| `أزور_كوزموس_كوسموس_قسّم_مفتاح_نول_قسّم_مفتاح_قيمة` | `azure.cosmos.partition_key.NullPartitionKeyValue` | دالة |
| `أزور_كوزموس_كوسموس_كوسموس_كلينت_كوسموس_كلينت` | `azure.cosmos.cosmos_client.CosmosClient` | دالة |
| `أزور_كوزموس_كوسموس_كوسموس_كلينت_كوسموس_كلينت_أغلق` | `azure.cosmos.cosmos_client.CosmosClient.close` | دالة |
| `أزور_كوزموس_كوسموس_كوسموس_كلينت_كوسموس_كلينت_إنشاء_داتاباس` | `azure.cosmos.cosmos_client.CosmosClient.create_database` | دالة |
| `أزور_كوزموس_كوسموس_كوسموس_كلينت_كوسموس_كلينت_إنشاء_داتاباس_يف_نوت_يكسيستس` | `azure.cosmos.cosmos_client.CosmosClient.create_database_if_not_exists` | دالة |
| `أزور_كوزموس_كوسموس_كوسموس_كلينت_كوسموس_كلينت_احذف_داتاباس` | `azure.cosmos.cosmos_client.CosmosClient.delete_database` | دالة |
| `أزور_كوزموس_كوسموس_كوسموس_كلينت_كوسموس_كلينت_جلب_داتاباس_اكاونت` | `azure.cosmos.cosmos_client.CosmosClient.get_database_account` | دالة |
| `أزور_كوزموس_كوسموس_كوسموس_كلينت_كوسموس_كلينت_جلب_داتاباس_كلينت` | `azure.cosmos.cosmos_client.CosmosClient.get_database_client` | دالة |
| `أزور_كوزموس_كوسموس_كوسموس_كلينت_كوسموس_كلينت_فروم_كونيكتيون_نص` | `azure.cosmos.cosmos_client.CosmosClient.from_connection_string` | دالة |
| `أزور_كوزموس_كوسموس_كوسموس_كلينت_كوسموس_كلينت_قائمة_داتاباسيس` | `azure.cosmos.cosmos_client.CosmosClient.list_databases` | دالة |
| `أزور_كوزموس_كوسموس_كوسموس_كلينت_كوسموس_كلينت_كويري_داتاباسيس` | `azure.cosmos.cosmos_client.CosmosClient.query_databases` | دالة |
| `أزور_كوزموس_كوسموس_كونتينير_كونتينير_بروكسي` | `azure.cosmos.container.ContainerProxy` | دالة |
| `أزور_كوزموس_كوسموس_كونتينير_كونتينير_بروكسي_إنشاء_عنصر` | `azure.cosmos.container.ContainerProxy.create_item` | دالة |
| `أزور_كوزموس_كوسموس_كونتينير_كونتينير_بروكسي_احذف_عنصر` | `azure.cosmos.container.ContainerProxy.delete_item` | دالة |
| `أزور_كوزموس_كوسموس_كونتينير_كونتينير_بروكسي_احذف_كل_عناصر_حسب_قسّم_مفتاح` | `azure.cosmos.container.ContainerProxy.delete_all_items_by_partition_key` | دالة |
| `أزور_كوزموس_كوسموس_كونتينير_كونتينير_بروكسي_احذف_كونفليكت` | `azure.cosmos.container.ContainerProxy.delete_conflict` | دالة |
| `أزور_كوزموس_كوسموس_كونتينير_كونتينير_بروكسي_اقرأ` | `azure.cosmos.container.ContainerProxy.read` | دالة |
| `أزور_كوزموس_كوسموس_كونتينير_كونتينير_بروكسي_اقرأ_عناصر` | `azure.cosmos.container.ContainerProxy.read_items` | دالة |
| `أزور_كوزموس_كوسموس_كونتينير_كونتينير_بروكسي_اقرأ_عنصر` | `azure.cosmos.container.ContainerProxy.read_item` | دالة |
| `أزور_كوزموس_كوسموس_كونتينير_كونتينير_بروكسي_اقرأ_فيد_رانجيس` | `azure.cosmos.container.ContainerProxy.read_feed_ranges` | دالة |
| `أزور_كوزموس_كوسموس_كونتينير_كونتينير_بروكسي_اقرأ_كل_عناصر` | `azure.cosmos.container.ContainerProxy.read_all_items` | دالة |
| `أزور_كوزموس_كوسموس_كونتينير_كونتينير_بروكسي_اقرأ_وفير` | `azure.cosmos.container.ContainerProxy.read_offer` | دالة |
| `أزور_كوزموس_كوسموس_كونتينير_كونتينير_بروكسي_باتش_عنصر` | `azure.cosmos.container.ContainerProxy.patch_item` | دالة |
| `أزور_كوزموس_كوسموس_كونتينير_كونتينير_بروكسي_جلب_ثراوغبوت` | `azure.cosmos.container.ContainerProxy.get_throughput` | دالة |
| `أزور_كوزموس_كوسموس_كونتينير_كونتينير_بروكسي_جلب_كونفليكت` | `azure.cosmos.container.ContainerProxy.get_conflict` | دالة |
| `أزور_كوزموس_كوسموس_كونتينير_كونتينير_بروكسي_جلب_لاتيست_سيسيون_توكين` | `azure.cosmos.container.ContainerProxy.get_latest_session_token` | دالة |
| `أزور_كوزموس_كوسموس_كونتينير_كونتينير_بروكسي_ريبلاك_ثراوغبوت` | `azure.cosmos.container.ContainerProxy.replace_throughput` | دالة |
| `أزور_كوزموس_كوسموس_كونتينير_كونتينير_بروكسي_ريبلاك_عنصر` | `azure.cosmos.container.ContainerProxy.replace_item` | دالة |
| `أزور_كوزموس_كوسموس_كونتينير_كونتينير_بروكسي_سيمانتيك_ريرانك` | `azure.cosmos.container.ContainerProxy.semantic_rerank` | دالة |
| `أزور_كوزموس_كوسموس_كونتينير_كونتينير_بروكسي_فيد_مدى_فروم_قسّم_مفتاح` | `azure.cosmos.container.ContainerProxy.feed_range_from_partition_key` | دالة |
| `أزور_كوزموس_كوسموس_كونتينير_كونتينير_بروكسي_قائمة_كونفليكتس` | `azure.cosmos.container.ContainerProxy.list_conflicts` | دالة |
| `أزور_كوزموس_كوسموس_كونتينير_كونتينير_بروكسي_كويري_عناصر` | `azure.cosmos.container.ContainerProxy.query_items` | دالة |
| `أزور_كوزموس_كوسموس_كونتينير_كونتينير_بروكسي_كويري_عناصر_تشانج_فيد` | `azure.cosmos.container.ContainerProxy.query_items_change_feed` | دالة |
| `أزور_كوزموس_كوسموس_كونتينير_كونتينير_بروكسي_كويري_كونفليكتس` | `azure.cosmos.container.ContainerProxy.query_conflicts` | دالة |
| `أزور_كوزموس_كوسموس_كونتينير_كونتينير_بروكسي_هل_فيد_مدى_سوبسيت` | `azure.cosmos.container.ContainerProxy.is_feed_range_subset` | دالة |
| `أزور_كوزموس_كوسموس_كونتينير_كونتينير_بروكسي_وبسيرت_عنصر` | `azure.cosmos.container.ContainerProxy.upsert_item` | دالة |
| `أزور_كوزموس_كوسموس_كونتينير_كونتينير_بروكسي_يكسيكوت_عنصر_باتش` | `azure.cosmos.container.ContainerProxy.execute_item_batch` | دالة |
| `أزور_كوزموس_كوسموس_هتب_كونستانتس_SDK_سوبورتيد_كابابيليتيس` | `azure.cosmos.http_constants.SDKSupportedCapabilities` | دالة |
| `أزور_كوزموس_كوسموس_هتب_كونستانتس_ديليميتيرس` | `azure.cosmos.http_constants.Delimiters` | دالة |
| `أزور_كوزموس_كوسموس_هتب_كونستانتس_ريساورك_نوع` | `azure.cosmos.http_constants.ResourceType` | دالة |
| `أزور_كوزموس_كوسموس_هتب_كونستانتس_ريساورك_نوع_هل_كوليكتيون_تشيلد` | `azure.cosmos.http_constants.ResourceType.IsCollectionChild` | دالة |
| `أزور_كوزموس_كوسموس_هتب_كونستانتس_ستاتوس_كوديس` | `azure.cosmos.http_constants.StatusCodes` | دالة |
| `أزور_كوزموس_كوسموس_هتب_كونستانتس_سوب_ستاتوس_كوديس` | `azure.cosmos.http_constants.SubStatusCodes` | دالة |
| `أزور_كوزموس_كوسموس_هتب_كونستانتس_فيرسيونس` | `azure.cosmos.http_constants.Versions` | دالة |
| `أزور_كوزموس_كوسموس_هتب_كونستانتس_كوكي_هيديرس` | `azure.cosmos.http_constants.CookieHeaders` | دالة |
| `أزور_كوزموس_كوسموس_هتب_كونستانتس_كويري_سترينجس` | `azure.cosmos.http_constants.QueryStrings` | دالة |
| `أزور_كوزموس_كوسموس_هتب_كونستانتس_هتب_ستاتوس_ديسكريبتيونس` | `azure.cosmos.http_constants.HttpStatusDescriptions` | دالة |
| `أزور_كوزموس_كوسموس_هتب_كونستانتس_هتب_كونتيكست_بروبيرتيس` | `azure.cosmos.http_constants.HttpContextProperties` | دالة |
| `أزور_كوزموس_كوسموس_هتب_كونستانتس_هتب_ليستينير_خطأ_كوديس` | `azure.cosmos.http_constants.HttpListenerErrorCodes` | دالة |
| `أزور_كوزموس_كوسموس_هتب_كونستانتس_هتب_ميثودس` | `azure.cosmos.http_constants.HttpMethods` | دالة |
| `أزور_كوزموس_كوسموس_هتب_كونستانتس_هتب_هيدير_بريفيرينك_توكينس` | `azure.cosmos.http_constants.HttpHeaderPreferenceTokens` | دالة |
| `أزور_كوزموس_كوسموس_هتب_كونستانتس_هتب_هيديرس` | `azure.cosmos.http_constants.HttpHeaders` | دالة |
| `أزور_كوزموس_كوسموس_وسير_وسير_بروكسي` | `azure.cosmos.user.UserProxy` | دالة |
| `أزور_كوزموس_كوسموس_وسير_وسير_بروكسي_إنشاء_بيرميسيون` | `azure.cosmos.user.UserProxy.create_permission` | دالة |
| `أزور_كوزموس_كوسموس_وسير_وسير_بروكسي_احذف_بيرميسيون` | `azure.cosmos.user.UserProxy.delete_permission` | دالة |
| `أزور_كوزموس_كوسموس_وسير_وسير_بروكسي_اقرأ` | `azure.cosmos.user.UserProxy.read` | دالة |
| `أزور_كوزموس_كوسموس_وسير_وسير_بروكسي_جلب_بيرميسيون` | `azure.cosmos.user.UserProxy.get_permission` | دالة |
| `أزور_كوزموس_كوسموس_وسير_وسير_بروكسي_ريبلاك_بيرميسيون` | `azure.cosmos.user.UserProxy.replace_permission` | دالة |
| `أزور_كوزموس_كوسموس_وسير_وسير_بروكسي_قائمة_بيرميسيونس` | `azure.cosmos.user.UserProxy.list_permissions` | دالة |
| `أزور_كوزموس_كوسموس_وسير_وسير_بروكسي_كويري_بيرميسيونس` | `azure.cosmos.user.UserProxy.query_permissions` | دالة |
| `أزور_كوزموس_كوسموس_وسير_وسير_بروكسي_وبسيرت_بيرميسيون` | `azure.cosmos.user.UserProxy.upsert_permission` | دالة |
| `أزور_كوزموس_كوسموس_وفير_ثراوغبوت_بروبيرتيس` | `azure.cosmos.offer.ThroughputProperties` | دالة |
| `أزور_كوزموس_كوسموس_وفير_ثراوغبوت_بروبيرتيس_جلب_ريسبونس_هيديرس` | `azure.cosmos.offer.ThroughputProperties.get_response_headers` | دالة |
| `أزور_كوزموس_كوسموس_يكسيبتيونس_كوسموس_اكسيس_شرط_فيليد_خطأ` | `azure.cosmos.exceptions.CosmosAccessConditionFailedError` | دالة |
| `أزور_كوزموس_كوسموس_يكسيبتيونس_كوسموس_باتش_وبيراتيون_خطأ` | `azure.cosmos.exceptions.CosmosBatchOperationError` | دالة |
| `أزور_كوزموس_كوسموس_يكسيبتيونس_كوسموس_ريساورك_نوت_فاوند_خطأ` | `azure.cosmos.exceptions.CosmosResourceNotFoundError` | دالة |
| `أزور_كوزموس_كوسموس_يكسيبتيونس_كوسموس_ريساورك_يكسيستس_خطأ` | `azure.cosmos.exceptions.CosmosResourceExistsError` | دالة |
| `أزور_كوزموس_كوسموس_يكسيبتيونس_كوسموس_كلينت_مهلة_خطأ` | `azure.cosmos.exceptions.CosmosClientTimeoutError` | دالة |
| `أزور_كوزموس_كوسموس_يكسيبتيونس_كوسموس_هتب_ريسبونس_خطأ` | `azure.cosmos.exceptions.CosmosHttpResponseError` | دالة |
| `أزور_كوزموس_كوسموس_دوكومينتس_TYPE_تشيكينج` | `azure.cosmos.documents.TYPE_CHECKING` | ثابت |
| `أزور_كوزموس_كوسموس_فيرسيون` | `azure.cosmos.VERSION` | ثابت |
| `أزور_كوزموس_كوسموس_كوسموس_كلينت_TYPE_تشيكينج` | `azure.cosmos.cosmos_client.TYPE_CHECKING` | ثابت |
| `أزور_كوزموس_كوسموس_هتب_كونستانتس_SDK_سوبورتيد_كابابيليتيس_NONE` | `azure.cosmos.http_constants.SDKSupportedCapabilities.NONE` | ثابت |
| `أزور_كوزموس_كوسموس_هتب_كونستانتس_SDK_سوبورتيد_كابابيليتيس_قسّم_MERGE` | `azure.cosmos.http_constants.SDKSupportedCapabilities.PARTITION_MERGE` | ثابت |
| `أزور_كوزموس_كوسموس_هتب_كونستانتس_ستاتوس_كوديس_BAD_ريكويست` | `azure.cosmos.http_constants.StatusCodes.BAD_REQUEST` | ثابت |
| `أزور_كوزموس_كوسموس_هتب_كونستانتس_ستاتوس_كوديس_GONE` | `azure.cosmos.http_constants.StatusCodes.GONE` | ثابت |
| `أزور_كوزموس_كوسموس_هتب_كونستانتس_ستاتوس_كوديس_NOT_FOUND` | `azure.cosmos.http_constants.StatusCodes.NOT_FOUND` | ثابت |
| `أزور_كوزموس_كوسموس_هتب_كونستانتس_ستاتوس_كوديس_NOT_موديفيد` | `azure.cosmos.http_constants.StatusCodes.NOT_MODIFIED` | ثابت |
| `أزور_كوزموس_كوسموس_هتب_كونستانتس_ستاتوس_كوديس_NO_كونتينت` | `azure.cosmos.http_constants.StatusCodes.NO_CONTENT` | ثابت |
| `أزور_كوزموس_كوسموس_هتب_كونستانتس_ستاتوس_كوديس_OK` | `azure.cosmos.http_constants.StatusCodes.OK` | ثابت |
| `أزور_كوزموس_كوسموس_هتب_كونستانتس_ستاتوس_كوديس_RETRY_WITH` | `azure.cosmos.http_constants.StatusCodes.RETRY_WITH` | ثابت |
| `أزور_كوزموس_كوسموس_هتب_كونستانتس_ستاتوس_كوديس_TOO_MANY_ريكويستس` | `azure.cosmos.http_constants.StatusCodes.TOO_MANY_REQUESTS` | ثابت |
| `أزور_كوزموس_كوسموس_هتب_كونستانتس_ستاتوس_كوديس_اكسيبتيد` | `azure.cosmos.http_constants.StatusCodes.ACCEPTED` | ثابت |
| `أزور_كوزموس_كوسموس_هتب_كونستانتس_ستاتوس_كوديس_بريكونديتيون_فيليد` | `azure.cosmos.http_constants.StatusCodes.PRECONDITION_FAILED` | ثابت |
| `أزور_كوزموس_كوسموس_هتب_كونستانتس_ستاتوس_كوديس_ريكويست_مهلة` | `azure.cosmos.http_constants.StatusCodes.REQUEST_TIMEOUT` | ثابت |
| `أزور_كوزموس_كوسموس_هتب_كونستانتس_ستاتوس_كوديس_ريكويست_ينتيتي_TOO_LARGE` | `azure.cosmos.http_constants.StatusCodes.REQUEST_ENTITY_TOO_LARGE` | ثابت |
| `أزور_كوزموس_كوسموس_هتب_كونستانتس_ستاتوس_كوديس_سيرفيك_ونافيلابل` | `azure.cosmos.http_constants.StatusCodes.SERVICE_UNAVAILABLE` | ثابت |
| `أزور_كوزموس_كوسموس_هتب_كونستانتس_ستاتوس_كوديس_فوربيدين` | `azure.cosmos.http_constants.StatusCodes.FORBIDDEN` | ثابت |
| `أزور_كوزموس_كوسموس_هتب_كونستانتس_ستاتوس_كوديس_فيليد_ديبيندينسي` | `azure.cosmos.http_constants.StatusCodes.FAILED_DEPENDENCY` | ثابت |
| `أزور_كوزموس_كوسموس_هتب_كونستانتس_ستاتوس_كوديس_كريتيد` | `azure.cosmos.http_constants.StatusCodes.CREATED` | ثابت |
| `أزور_كوزموس_كوسموس_هتب_كونستانتس_ستاتوس_كوديس_كونفليكت` | `azure.cosmos.http_constants.StatusCodes.CONFLICT` | ثابت |
| `أزور_كوزموس_كوسموس_هتب_كونستانتس_ستاتوس_كوديس_ميثود_NOT_الويد` | `azure.cosmos.http_constants.StatusCodes.METHOD_NOT_ALLOWED` | ثابت |
| `أزور_كوزموس_كوسموس_هتب_كونستانتس_ستاتوس_كوديس_وبيراتيون_باوسيد` | `azure.cosmos.http_constants.StatusCodes.OPERATION_PAUSED` | ثابت |
| `أزور_كوزموس_كوسموس_هتب_كونستانتس_ستاتوس_كوديس_وبيراتيون_كانسيليد` | `azure.cosmos.http_constants.StatusCodes.OPERATION_CANCELLED` | ثابت |
| `أزور_كوزموس_كوسموس_هتب_كونستانتس_ستاتوس_كوديس_وناوثوريزيد` | `azure.cosmos.http_constants.StatusCodes.UNAUTHORIZED` | ثابت |
| `أزور_كوزموس_كوسموس_هتب_كونستانتس_ستاتوس_كوديس_ينتيرنال_سيرفير_ERROR` | `azure.cosmos.http_constants.StatusCodes.INTERNAL_SERVER_ERROR` | ثابت |
| `أزور_كوزموس_كوسموس_هتب_كونستانتس_سوب_ستاتوس_كوديس_AAD_ريكويست_NOT_اوثوريزيد` | `azure.cosmos.http_constants.SubStatusCodes.AAD_REQUEST_NOT_AUTHORIZED` | ثابت |
| `أزور_كوزموس_كوسموس_هتب_كونستانتس_سوب_ستاتوس_كوديس_CROSS_قسّم_QUERY_NOT_سيرفابل` | `azure.cosmos.http_constants.SubStatusCodes.CROSS_PARTITION_QUERY_NOT_SERVABLE` | ثابت |
| `أزور_كوزموس_كوسموس_هتب_كونستانتس_سوب_ستاتوس_كوديس_NAME_CACHE_IS_STALE` | `azure.cosmos.http_constants.SubStatusCodes.NAME_CACHE_IS_STALE` | ثابت |
| `أزور_كوزموس_كوسموس_هتب_كونستانتس_سوب_ستاتوس_كوديس_OWNER_ريساورك_NOT_FOUND` | `azure.cosmos.http_constants.SubStatusCodes.OWNER_RESOURCE_NOT_FOUND` | ثابت |
| `أزور_كوزموس_كوسموس_هتب_كونستانتس_سوب_ستاتوس_كوديس_READ_سيسيون_نوتافيلابل` | `azure.cosmos.http_constants.SubStatusCodes.READ_SESSION_NOTAVAILABLE` | ثابت |
| `أزور_كوزموس_كوسموس_هتب_كونستانتس_سوب_ستاتوس_كوديس_WRITE_فوربيدين` | `azure.cosmos.http_constants.SubStatusCodes.WRITE_FORBIDDEN` | ثابت |
| `أزور_كوزموس_كوسموس_هتب_كونستانتس_سوب_ستاتوس_كوديس_بروفيسيون_LIMIT_ريتشيد` | `azure.cosmos.http_constants.SubStatusCodes.PROVISION_LIMIT_REACHED` | ثابت |
| `أزور_كوزموس_كوسموس_هتب_كونستانتس_سوب_ستاتوس_كوديس_ثراوغبوت_OFFER_NOT_FOUND` | `azure.cosmos.http_constants.SubStatusCodes.THROUGHPUT_OFFER_NOT_FOUND` | ثابت |
| `أزور_كوزموس_كوسموس_هتب_كونستانتس_سوب_ستاتوس_كوديس_داتاباس_اكاونت_NOT_FOUND` | `azure.cosmos.http_constants.SubStatusCodes.DATABASE_ACCOUNT_NOT_FOUND` | ثابت |
| `أزور_كوزموس_كوسموس_هتب_كونستانتس_سوب_ستاتوس_كوديس_راوتينج_MAP_سنابشوت_ينكونسيستينت` | `azure.cosmos.http_constants.SubStatusCodes.ROUTING_MAP_SNAPSHOT_INCONSISTENT` | ثابت |
| `أزور_كوزموس_كوسموس_هتب_كونستانتس_سوب_ستاتوس_كوديس_ريدوندانت_كوليكتيون_PUT` | `azure.cosmos.http_constants.SubStatusCodes.REDUNDANT_COLLECTION_PUT` | ثابت |
| `أزور_كوزموس_كوسموس_هتب_كونستانتس_سوب_ستاتوس_كوديس_شاريد_ثراوغبوت_OFFER_GROW_NOT_نيديد` | `azure.cosmos.http_constants.SubStatusCodes.SHARED_THROUGHPUT_OFFER_GROW_NOT_NEEDED` | ثابت |
| `أزور_كوزموس_كوسموس_هتب_كونستانتس_سوب_ستاتوس_كوديس_شاريد_ثراوغبوت_داتاباس_QUOTA_يكسيديد` | `azure.cosmos.http_constants.SubStatusCodes.SHARED_THROUGHPUT_DATABASE_QUOTA_EXCEEDED` | ثابت |
| `أزور_كوزموس_كوسموس_هتب_كونستانتس_سوب_ستاتوس_كوديس_قسّم_KEY_RANGE_GONE` | `azure.cosmos.http_constants.SubStatusCodes.PARTITION_KEY_RANGE_GONE` | ثابت |
| `أزور_كوزموس_كوسموس_هتب_كونستانتس_سوب_ستاتوس_كوديس_قسّم_KEY_ميسماتش` | `azure.cosmos.http_constants.SubStatusCodes.PARTITION_KEY_MISMATCH` | ثابت |
| `أزور_كوزموس_كوسموس_هتب_كونستانتس_سوب_ستاتوس_كوديس_كوليكتيون_RID_ميسماتش` | `azure.cosmos.http_constants.SubStatusCodes.COLLECTION_RID_MISMATCH` | ثابت |
| `أزور_كوزموس_كوسموس_هتب_كونستانتس_سوب_ستاتوس_كوديس_كومبليتينج_SPLIT` | `azure.cosmos.http_constants.SubStatusCodes.COMPLETING_SPLIT` | ثابت |
| `أزور_كوزموس_كوسموس_هتب_كونستانتس_سوب_ستاتوس_كوديس_كومبليتينج_قسّم_ميجراتيون` | `azure.cosmos.http_constants.SubStatusCodes.COMPLETING_PARTITION_MIGRATION` | ثابت |
| `أزور_كوزموس_كوسموس_هتب_كونستانتس_سوب_ستاتوس_كوديس_كونتينير_إنشاء_IN_بروجريس` | `azure.cosmos.http_constants.SubStatusCodes.CONTAINER_CREATE_IN_PROGRESS` | ثابت |
| `أزور_كوزموس_كوسموس_هتب_كونستانتس_سوب_ستاتوس_كوديس_كونفليكت_WITH_كونترول_PLANE` | `azure.cosmos.http_constants.SubStatusCodes.CONFLICT_WITH_CONTROL_PLANE` | ثابت |
| `أزور_كوزموس_كوسموس_هتب_كونستانتس_سوب_ستاتوس_كوديس_ونكنون` | `azure.cosmos.http_constants.SubStatusCodes.UNKNOWN` | ثابت |
| `أزور_كوزموس_كوسموس_هتب_كونستانتس_سوب_ستاتوس_كوديس_ينسوفيسينت_بيندابل_بارتيتيونس` | `azure.cosmos.http_constants.SubStatusCodes.INSUFFICIENT_BINDABLE_PARTITIONS` | ثابت |
| `أزور_كوزموس_كوسموس_هتب_كونستانتس_هتب_ستاتوس_ديسكريبتيونس_OK` | `azure.cosmos.http_constants.HttpStatusDescriptions.OK` | ثابت |
| `أزور_كوزموس_كوسموس_هتب_كونستانتس_هتب_ليستينير_خطأ_كوديس_ERROR_كونيكتيون_ينفاليد` | `azure.cosmos.http_constants.HttpListenerErrorCodes.ERROR_CONNECTION_INVALID` | ثابت |
| `أزور_كوزموس_كوسموس_هتب_كونستانتس_هتب_ليستينير_خطأ_كوديس_ERROR_وبيراتيون_ابورتيد` | `azure.cosmos.http_constants.HttpListenerErrorCodes.ERROR_OPERATION_ABORTED` | ثابت |
| `أزور_كوزموس_كوسموس_هتب_كونستانتس_هتب_هيديرس_AIM` | `azure.cosmos.http_constants.HttpHeaders.AIM` | ثابت |
| `أزور_كوزموس_كوسموس_هتب_كونستانتس_هتب_هيديرس_LSN` | `azure.cosmos.http_constants.HttpHeaders.LSN` | ثابت |
| `أزور_كوزموس_كوسموس_وفير_TYPE_تشيكينج` | `azure.cosmos.offer.TYPE_CHECKING` | ثابت |
