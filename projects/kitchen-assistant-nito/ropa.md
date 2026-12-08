# Record of processing activities (RoPA)

Controller: the owner of Nitoka (contact and address: settled in T-106).
Last updated: 2026-12-08. Sources: D-012, D-013, D-015, D-017, `supabase/migrations`, `.env.example`.

## Processors and regions

| Processor | Purpose | Region | Transfer basis | DPA |
|---|---|---|---|---|
| Supabase | Database and file storage | eu-west-1 (Ireland) | Stays in the EU/EEA, no transfer; EU SCCs and UK Addendum in the DPA for any support access from elsewhere | [x] Forms part of the Supabase Terms, accepted with them (no separate signing); https://supabase.com/legal/customer-resources/data-processing-addendum |
| Vercel | Hosting, serverless API functions | Functions pinned to dub1 (Dublin); static assets served from the global edge | EU functions; edge delivery covered by the DPA: EU SCCs 2021/914 (Modules 1-3) and UK Addendum B.1.0 | [x] Binding on entering the Agreement; applies to Pro and Enterprise plans. Account upgraded to Pro on 2026-12-08. https://vercel.com/legal/dpa (effective 2026-03-31) |
| Auth0 | Sign-in and identity | Tenant `nitoka-dev` in the UK region (cannot be changed, D-017) | EU adequacy decision for the UK; DPA also incorporates EU SCCs and UK Addendum | [x] Signed through Okta's DocuSign form on 2026-12-07, countersigned by Okta, envelope status Completed (copy kept by the owner) |
| Upstash | Rate-limit counters (optional) | eu-west-2 (London, UK) | EU adequacy decision for the UK for the data stored in London; EU-US Data Privacy Framework (Upstash Inc. certified) and SCCs for Upstash Inc. in the US | [x] Incorporated into the Upstash Terms of Service (DPA last updated April 2025), no signing: https://upstash.com/static/trust/dpa.pdf |

## Processing activities

| Activity | Data | Subjects | Lawful basis | Processor | Retention |
|---|---|---|---|---|---|
| Account and sign-in | Email, email_verified, Auth0 subject, name, display name, picture | Users | Contract (Art. 6(1)(b)) | Auth0, Supabase | Until account deletion |
| Profile | Display name, bio, display picture | Users | Contract | Supabase | Until account deletion |
| Recipes, books, favourites, shopping list | User-authored text, images, import source URLs | Users | Contract | Supabase | Until the user deletes them or the account |
| Credits and ledger (frozen, D-006) | Credit balance, ledger rows, purchases | Users | Contract; legal obligation for any financial record | Supabase | Kept as data, UI hidden; removed with the account unless bookkeeping law requires otherwise |
| Rate limiting | Client IP (from platform headers), hashed or keyed per user where signed in | Visitors, users | Legitimate interest: abuse prevention (Art. 6(1)(f)) | Upstash, Vercel | Short-lived counters, expire automatically |
| Hosting logs | IP, request metadata | Visitors | Legitimate interest: security and operation | Vercel | Up to 2 weeks (Vercel Pro log timeline, checked 2026-12-08) |

## Account deletion and `pending_auth0_deletions`

- Deleting an account removes the user's rows in Supabase.
- The Auth0 login record is removed within 30 days of deletion.
- Table `pending_auth0_deletions` holds the Auth0 subject (`auth0_sub`) and a removal deadline of 30 days. RLS is on, no policies; only the service role reads it.
- Auth0 management credentials (`AUTH0_MANAGEMENT_CLIENT_ID`, `AUTH0_MANAGEMENT_CLIENT_SECRET`) are optional. When they are absent the owner removes queued rows by hand in the Auth0 dashboard. As of 2026-12-08 they are not set in production, so the owner removes each queued Auth0 login record by hand within 30 days (T-108 tracks this).

## Open items for the owner

None. DPAs, regions and retention are recorded above.
