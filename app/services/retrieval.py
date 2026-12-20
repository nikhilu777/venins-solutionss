def retrieve_context(query: str) -> list[str]:
    catalog = {
        "analytics": "Data Analytics: dashboards, BI reporting, data engineering, ETL pipelines and predictive analytics",
        "database": "Database Administration: PostgreSQL, MongoDB, SQL Server, Oracle and MySQL operations",
        "dba": "Database Administration: tuning, high availability, replication, backup, recovery and 24x7 support",
        "web": "Web Application Development: custom portals, REST APIs and enterprise applications",
        "ai": "AI Solutions: assistants, RAG document search, predictive models and process automation",
        "consulting": "IT Consulting: architecture, cloud migration and project delivery",
    }
    return [text for keyword, text in catalog.items() if keyword in query]
