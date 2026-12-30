SELECT 'colonne' AS genre, table_schema AS base, table_name AS nom, column_name AS detail
  FROM information_schema.columns
 WHERE table_schema NOT IN ('mysql','sys','information_schema','performance_schema')
   AND (generation_expression REGEXP '(md5|sha1?)[(]' OR column_default REGEXP '(md5|sha1?)[(]')
UNION ALL
SELECT 'index', table_schema, table_name, index_name
  FROM information_schema.statistics
 WHERE table_schema NOT IN ('mysql','sys','information_schema','performance_schema')
   AND expression REGEXP '(md5|sha1?)[(]'
UNION ALL
SELECT 'check', constraint_schema, constraint_name, check_clause
  FROM information_schema.check_constraints
 WHERE check_clause REGEXP '(md5|sha1?)[(]'
UNION ALL
SELECT 'vue', table_schema, table_name, ''
  FROM information_schema.views
 WHERE table_schema NOT IN ('mysql','sys') AND view_definition REGEXP '(md5|sha1?)[(]'
UNION ALL
SELECT 'declencheur', trigger_schema, trigger_name, event_object_table
  FROM information_schema.triggers
 WHERE trigger_schema NOT IN ('mysql','sys') AND action_statement REGEXP '(md5|sha1?)[[:space:]]*[(]'
UNION ALL
SELECT 'routine', routine_schema, routine_name, routine_type
  FROM information_schema.routines
 WHERE routine_schema NOT IN ('mysql','sys') AND routine_definition REGEXP '(md5|sha1?)[[:space:]]*[(]'
UNION ALL
SELECT 'evenement', event_schema, event_name, ''
  FROM information_schema.events
 WHERE event_definition REGEXP '(md5|sha1?)[[:space:]]*[(]';
