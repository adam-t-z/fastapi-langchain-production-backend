Here’s a concise version including the note about Supabase giving a “weird” host link:

---

# Database Setup (PostgreSQL / Supabase)

## 1. Create a Database

* Use local PostgreSQL, or
* Use **[Supabase](https://supabase.com/)**

---

## 2. Configure `.env`

### A. Local Docker

```bash
POSTGRES_HOST=db
POSTGRES_PORT=5432
POSTGRES_DB=postgres
POSTGRES_USER=postgres
POSTGRES_PASSWORD=postgres
```

---

### B. Supabase (Remote)

Supabase sometimes gives a connection string like:

```
postgres://postgres:password@aws-0-[region].pooler.supabase.com:5432/postgres
```

You **should extract the parts** for `.env` like this:

```bash
POSTGRES_HOST=aws-0-[region].pooler.supabase.com   # remove postgres://user:pass@
POSTGRES_PORT=5432
POSTGRES_DB=postgres
POSTGRES_USER=postgres.[your-project-ref]
POSTGRES_PASSWORD=your_password
```

---

## 3. Passwords with `@` or Special Characters

Encode special characters in `.env`:
 
```bash
my@password → my%40password
my#pass → my%23pass
```

---

## 4. Initialize Database

ORM auto-creates tables. But to do manually:

```bash
psql -h <host> -U postgres -d postgres -f schema.sql
```

