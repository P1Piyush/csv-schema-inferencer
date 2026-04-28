# 🏗️ CSV Schema Inferencer

<p align="center">
  <img src="https://img.shields.io/badge/SQL-Generation-blue.svg">
  <img src="https://img.shields.io/badge/Data-Pipelines-green.svg">
</p>

A lightning-fast script that reads the first 1,000 rows of massive CSV files, infers the exact data types (INTEGER, FLOAT, TIMESTAMP, VARCHAR), and automatically generates the target `CREATE TABLE` SQL statement.

## 🚀 Usage
```bash
python3 infer.py dataset.csv
```
Never manually write a DDL statement for an external dataset again. Supports Postgres, MySQL, and SQLite dialects.
