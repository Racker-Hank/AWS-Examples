GRANT ALTER, CREATE, DROP, INDEX, INSERT, UPDATE, DELETE, SELECT, CREATE TEMPORARY TABLES
ON mydatabase.* TO 'admin'@'%';
GRANT ALL PRIVILEGES ON awsdms_control.* TO 'admin'@'%';
GRANT SELECT ON mysql.user TO 'admin'@'%';
GRANT SELECT ON mysql.db TO 'admin'@'%';
GRANT SELECT ON mysql.tables_priv TO 'admin'@'%';
GRANT SELECT ON mysql.role_edges TO 'admin'@'%';

-- Then run the following command to apply the grants to the MySQL database:
-- mysql -h <endpoint> -u admin -p --ssl-mode=REQUIRED < grants.sql