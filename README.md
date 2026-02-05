# SQL Profiler CE

A lightweight SQL & ORM profiler for **Odoo Community Edition**.

This module monkey-patches `odoo.sql_db.Cursor.execute` to log
execution time of SQL queries triggered by the ORM.

## Features

- Tracks **all SQL queries**
- Works with ORM and raw SQL
- Logs execution time in milliseconds
- No Enterprise license required
- Safe for development and staging

## Installation

1. Copy module into your `extra_addons` folder
2. Restart Odoo
3. Update apps list
4. Install **SQL Profiler CE**

## Usage

Just use Odoo normally.

Slow queries (>10 ms by default) will appear in logs:

