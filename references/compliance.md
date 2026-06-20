# Compliance Rules

Use this reference before collecting recruiting data.

## Allowed

- Use official public recruiting pages.
- Use normal website UI: search boxes, filters, pagination, and visible detail pages.
- Record only public job information.
- Keep request frequency low and human-like.
- Preserve a retrieval log with source URL, keyword, filter, page number, timestamp, and any limitation.

## Not Allowed

- Do not log in, apply to jobs, submit forms, edit accounts, or transmit user data.
- Do not use proxy pools, CAPTCHA solving, browser fingerprint hiding, API reverse engineering, or private endpoints.
- Do not collect personal data about employees, candidates, or recruiters.
- Do not bypass paywalls, browser safety interstitials, login walls, rate limits, abnormal-access pages, or risk-control prompts.

## Stop Conditions

Stop collection immediately and record the reason if the site shows:

- CAPTCHA or security verification;
- abnormal access, rate limit, or frequent request warnings;
- login required for job details;
- blocked network or official page unavailable;
- terms that prohibit the intended collection method.

If collection stops early, still write a partial retrieval log and label the final report as partial.
