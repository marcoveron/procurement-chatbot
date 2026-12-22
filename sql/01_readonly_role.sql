CREATE ROLE readonly_role LOGIN;

ALTER ROLE readonly_role PASSWORD :'readonly_password';

GRANT CONNECT ON DATABASE dncp TO readonly_role;
GRANT USAGE ON SCHEMA marts TO readonly_role;
GRANT SELECT ON ALL TABLES IN SCHEMA marts TO readonly_role;

ALTER DEFAULT PRIVILEGES FOR ROLE dncp IN SCHEMA marts
GRANT SELECT ON TABLES TO readonly_role;
