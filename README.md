# Security vulnerability remediation - Test Automation (with Python and SonarQube)

## Overview
Project involved reviewing a Python codebase analyzed with SonarQube. The scan flagged a security hotspot related to unsafe SQL query construction.

The goal was to analyze, validate risk, and implement a secure fix.

## Finding (security vulnerability)

In the file bad-app.py

query = "SELECT * FROM users WHERE id = " + user_id
cursor.execute(query)

This is a potential SQL injection risk, untrusted input directly concatenated without parameterization.

## Risk Analysis

The query is vulnerable to SQL injection because user input is concatenated directly into the SQL statement. This allows manipulation of query logic if malicious input is provided.

## Fix implementation

In the file better-app.py the code was modified to:

query = "SELECT * FROM users WHERE id = ?"
cursor.execute(query, (user_id,))

It works, because parameterized queries separate SQL logic from user input, preventing injection of malicious SQL commands.

## Validation
- rerun SonarQube scan
- hotspot resolved / marked as "safe"
- no new issues introduced

## Outcomes
- reduced security risk
- improved input handling
- aligned with secure coding practices

