# Database Rules — SQLite / Django ORM

- Read these rules before any database-related work. Assign a Database Agent and independent Database Reviewer.
- Use SQLite through Django ORM and version-controlled Django migrations.
- Never execute production database modifications automatically. Use isolated development/test databases and verify the database path/connection target before commands.
- Never expose credentials or production member data. Use sanitized fixtures.
- Use ORM bindings/parameterized queries. Avoid unsafe raw SQL, SQL injection, and N+1 queries.
- Design normalized models with explicit relationships, constraints, indexes, and appropriate `on_delete` behavior.
- Separate a book title/bibliographic record from each physical `BookCopy`; each physical copy must have a unique barcode/accession number.
- Preserve borrowing, return, fine, payment, and audit history. Do not hard-delete records with historical references.
- Use `transaction.atomic()` for multi-step circulation and payment operations. Design idempotent operations and handle concurrent requests safely.
- SQLite has limited write concurrency and does not provide the same row-level locking behavior as PostgreSQL. Do not assume `select_for_update()` provides production-grade concurrent checkout protection on SQLite. Assess deployment workload and document limitations.
- Use version-controlled migrations. Assess backward compatibility, locking, table size, indexes, constraints, and data integrity.
- Prefer reversible migrations; document rollback and backup/restore requirements. Do not assume rollback can recover deleted data.
- Require explicit approval for destructive operations, bulk updates, schema drops, production migration, and deployment.
- Test migrations and rollback where safe in non-production.
- Store the SQLite database on persistent storage; never place it in an ephemeral container layer.
- Back up the database and uploaded media consistently. Document restore steps and retention.
- Report migration impact, validation results, risks, and deployment sequence on the PR.
- Human operators approve and execute production changes separately.
