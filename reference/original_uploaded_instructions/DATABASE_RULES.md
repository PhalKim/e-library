# Database Rules

- Read these rules before any database-related work. Assign a Database Agent and independent Database Reviewer.
- Never execute production database modifications automatically. Use isolated development/test databases; verify connection target before running commands.
- Never expose credentials or production customer data. Use sanitized fixtures.
- Use parameterized queries or ORM bindings. Avoid SQL injection and N+1 queries.
- Use version-controlled migrations; assess backward compatibility, locking, table size, indexes, constraints and data integrity.
- Prefer reversible migrations; document rollback and backup/restore requirements. Do not assume rollback can recover deleted data.
- Require explicit approval for destructive operations, bulk updates, schema drops and production deployment.
- Test migrations and rollback where safe in non-production. Review query plans in an approved environment.
- Report migration impact, validation results, risks and deployment sequence on the PR. Human operators approve and execute production changes separately.
