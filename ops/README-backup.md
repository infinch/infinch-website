# Weekly off-site backup — one-time setup (about 5 minutes)

यह सेटअप हर रविवार पूरे database की एक copy अलग से, एक private GitHub repo में रखता है। Supabase project को कुछ हो जाए, तब भी data बचा रहेगा।

1. GitHub खोलें → **New repository** → name `infinch-backups` → **Private** चुनें → Create.
2. उस repo में **Add file → Create new file** → नाम लिखें `.github/workflows/backup.yml` → इस folder की `backup-workflow.yml` का पूरा text paste करें → Commit.
3. Supabase → project INFINCH → **Connect** (या Project Settings → Database) → **Connection string → URI (Session pooler)** copy करें। उसमें `[YOUR-PASSWORD]` की जगह database password डालें।
4. GitHub repo `infinch-backups` → **Settings → Secrets and variables → Actions → New repository secret** → Name `SUPABASE_DB_URL`, Value: step 3 वाली line → Save. (Password सिर्फ़ यहाँ जाता है, किसी chat में नहीं।)
5. **Actions** tab → "Weekly database backup" → **Run workflow** → 1–2 मिनट में हरा ✓ आएगा। नीचे "Artifacts" में `infinch-db-backup` file होगी।

Restore (developer): `pg_restore --clean --no-owner -d "<new database URL>" infinch-YYYY-MM-DD.dump`
