---
name: instagram-api
description: Configured Instagram Graph API access for @mongolianaitv (publish stories/posts/reels, schedule, insights). Holds the stored token name, account IDs, verified endpoints, limits and the scheduling design. Use WHENEVER a task involves posting to Instagram, Instagram stories, scheduling Instagram content, IG_TOKEN, graph.facebook.com Instagram calls, or the AiMedee Meta app.
---

# Instagram API (verified 2026-11-09)

## Credentials
- Secret store name: `IG_TOKEN` (system-user token, app AiMedee). Never `secret get` or print it. Use it only via `secret run IG_TOKEN -- <cmd>`; the value arrives as `$IG_TOKEN` in the subprocess.
- Scopes include `instagram_basic`, `instagram_content_publish`, `instagram_manage_comments`, `instagram_manage_insights`.
- Expiry: this token expires about 2027-01-08 (60 days from issue). Check with `debug_token` (`expires_at`). Renew: business.facebook.com/settings -> Users -> System users -> Generate token for app AiMedee, choose expiry **Never**, then user runs `secret set IG_TOKEN`.

## IDs (not secret)
- Instagram account: @mongolianaitv, IG user id `<IG_USER_ID>`
- Facebook Page: Cliply, id `<FB_PAGE_ID>`
- Meta app: AiMedee, app id `<META_APP_ID>`
- Business portfolio: Cliply . AI Video Clips

## Endpoints
Host is `https://graph.facebook.com/v23.0` (NOT graph.instagram.com; that is the old Instagram-login flow, closed to new apps).

Publish a story, two steps:
1. `POST /{ig-id}/media` with `media_type=STORIES` and `image_url=<public URL>` (or `video_url`), plus `access_token`. Returns `id` (creation id).
2. `POST /{ig-id}/media_publish` with `creation_id=<id>`.

Video: poll `GET /{creation_id}?fields=status_code` until `FINISHED` before step 2.
Media must be at a public URL (use Cloudflare R2).

## Hard limits
- API cannot delete posts, reels or stories (only comments). Stories vanish after 24h. Deleting a published post is manual in the app.
- No native schedule parameter. Scheduling must be our own.
- 100 API-published posts per 24h.

## Scheduling design (Cloudflare Free plan is enough, no $5 plan)
- D1 table (media_url, publish_at, status), created with `--location apac`.
- R2 for media, one Workers Cron Trigger every minute: pick `pending` rows with `publish_at <= now`, run the two publish calls, mark `done` or `failed`.
- Cancel or reschedule is only possible before publish (edit or delete the D1 row).
- Mongolia is UTC+8; cron runs in UTC. Cloudflare account: `<your_cf_secret_name>`.

## Publishing tool that works (2026-11-10)
- Local only (the user's rule, 2026-11-11): no R2, no Worker, no public URLs. Video goes up straight from the file with resumable upload: `POST /{ig-user}/media` with `upload_type=resumable` (+ `media_type=REELS` or `STORIES`, caption etc.) returns `{id, uri}`; then `POST <uri>` with headers `Authorization: OAuth <token>`, `offset: 0`, `file_size: <bytes>` and the raw bytes; then poll `status_code` until `FINISHED` and `media_publish`. Works only for videos up to ~30 s: on 2026-11-15 every test ≥40 s failed with `ProcessingFailedError` / `OIL FILE_DELETED` regardless of size, encoding or chunking. Longer reels go through `video_url` served from the Mac via a temporary cloudflared quick tunnel (user-approved exception to local-only), see the news-reel-top10 skill's `references/posting.md`.
- Tool: `news-reel/tools/ig_schedule.py <ed> "YYYY-MM-DD HH:MM"|now` copies the reel, story, caption and comments into `~/Library/Application Support/aitv/jobs/<ed>/` and installs the launchd agent `mn.aitv.ig-publish`, which every minute runs `secret run IG_TOKEN -- python3 …/aitv/bin/ig_publish.py run` and publishes the first due job. The Mac must be awake. launchd cannot read `~/Documents` without Full Disk Access, which is why the jobs live in Application Support. Uses curl because this Mac's python3 lacks SSL certs. Details in the news-reel-top10 skill's `references/posting.md`.
- Captions are one keyword line plus hashtags. No comments are posted at all (the user, 2026-11-15). The API cannot edit a caption after publishing (`(#3) Unknown method`), set the AI label, or pin comments.
- Measure with `news-reel/tools/ig_stats.py` (reach, likes/reach, shares/reach, `ig_reels_avg_watch_time`).

## Related
- Meta dashboard route: developers.facebook.com -> AiMedee -> Use cases -> "Manage messaging & content on Instagram" -> Customize -> API setup with Unified login. Do not click Submit in App Review; own-account posting needs no review.
