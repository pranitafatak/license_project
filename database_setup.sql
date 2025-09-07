
CREATE DATABASE IF NOT EXISTS license_db;

USE license_db;

CREATE TABLE license_data (
    id INT AUTO_INCREMENT PRIMARY KEY,
    license_no VARCHAR(20) UNIQUE,
    name VARCHAR(100),
    dob DATE,
    expiry_date DATE
);

INSERT INTO license_data (license_no, name, dob, expiry_date)
VALUES ('MH14 2024012345', 'Pranita Fatak', '2003-05-12', '2027-12-31');
