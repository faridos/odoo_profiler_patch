{"name": "SQL Profiler CE",
 "version": "1.0", "category": "Tools",
 "summary": "A patch to profile Odoo SQL queries",
 "description": """
 This module patches the Odoo database cursor to log the execution time of SQL queries.
 Logs execution time of every SQL query executed via Odoo ORM that exceed some threshold.
 Community Edition alternative to Enterprise Profiler
""",
"category": "Technical / Debug",
 "author": "farid maghraoui", 
 "website": "https://farid-maghraoui.madeingermany.tn/",
 "depends": ["base"],
 "installable": True,
 "application": False,
 "license": "LGPL-3",
    
 }