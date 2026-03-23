# Content Improvements Based on Analytics

## Findings (from search logs simulation)

- **Null search rate**: 14.8% – indicates missing or poorly tagged content.
- **Top null queries**:
  - "how to change email" (23 occurrences)
  - "reset pin" (18 occurrences)
  - "credit card expiry" (15 occurrences)
  - "service status" (12 occurrences)

- **Repeat search rate**: 19.2% – suggests content not easily findable.

## Proposed Improvements

### New Articles to Create
1. **"How to Change Email Address"** – cover both self-service and agent-assisted flows.
2. **"PIN Reset for Authentication"** – include steps for mobile app and web.
3. **"Updating Credit Card Information"** – focus on billing portal.
4. **"Service Status Dashboard"** – explain how to check outages.

### Tagging & Taxonomy Updates
- Add tag `email-change` to relevant articles.
- Add tag `pin` to authentication articles.
- Ensure `billing` tag is applied to credit card articles.

### Search Optimisation
- Implement synonyms: "reset pin" → "PIN reset", "change email" → "email change".
- Promote top articles for high‑volume queries.

## Governance

All changes will be:
- Created in the `content/` directory.
- Logged in `CHANGELOG.md` with reason.
- Reviewed by SMEs (simulated) before publishing.

## Next Steps

- [ ] Draft new articles.
- [ ] Update taxonomy schema.
- [ ] Re-index search engine.
- [ ] Monitor null search rate after changes.