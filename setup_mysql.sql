CREATE DATABASE IF NOT EXISTS pwa_db;
CREATE USER IF NOT EXISTS 'pwa_db_user'@`localhost` IDENTIFIED BY 'pwa_db_pwd';
GRANT ALL PRIVILEGES ON pwa_db.* TO 'pwa_db_user'@'localhost';
FLUSH PRIVILEGES;
