-- schema.sql
-- Fulfills Task 3 requirements for database schema definition

-- Drop tables if they already exist to ensure idempotency
DROP TABLE IF EXISTS reviews;
DROP TABLE IF EXISTS banks;

-- 1. Banks Table
CREATE TABLE banks (
    bank_id VARCHAR(50) PRIMARY KEY,
    bank_name VARCHAR(100) NOT NULL,
    app_name VARCHAR(100) NOT NULL
);

-- 2. Reviews Table
CREATE TABLE reviews (
    review_id VARCHAR(100) PRIMARY KEY,
    bank_id VARCHAR(50) NOT NULL,
    review_text TEXT NOT NULL,
    rating INTEGER NOT NULL,
    review_date DATE NOT NULL,
    sentiment_label VARCHAR(20) NOT NULL,
    sentiment_score NUMERIC(5, 4) NOT NULL,
    identified_theme VARCHAR(50) NOT NULL,
    source VARCHAR(50) NOT NULL,
    FOREIGN KEY (bank_id) REFERENCES banks(bank_id) ON DELETE CASCADE
);
