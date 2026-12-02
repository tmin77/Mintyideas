# Revamp log

Running record of the mintyideas.com revamp. Every session reads this first and adds a dated entry at the end.

## Decisions

| Decision | Choice |
| --- | --- |
| Which inbox gets what | collabs@mintyideas.com: UGC, product imagery, demos, sponsored posts, gifting and PR packages, affiliate. Tyler@mintyideas.com: consulting, strategy, everything else |
| Offers on the site | Two: Brand content and Social strategy and consulting. Website revamps and B2B campaign strategy become one "also available" line inside consulting; their old pages redirect |
| Creator channels to feature | @imarcadia, @429toomanytabs (TikTok and YouTube Shorts), @arcadianail. No Instagram |
| @selfspiritualcrystals | Remove from Work |
| Posit work | Keep, labeled as in-house brand work at Posit |
| Pricing on the site | "Packages start at $X" on Brand content (Tyler supplies X). Full rates in the media kit, sent on request |
| Media kit | Request-only, via a "Send me your media kit" checkbox on the collab form |
| Booking | Form first. Buttons say "Pitch a collab" and "Start a project." Optional Google Calendar booking link for consulting intro calls |
| Testimonials | Hidden until there is at least one real quote |
| Cookie banner | None for now. Privacy page in the footer, Google signals off. Revisit if targeting EU or UK brands |
| Google Search Console | Yes, in Phase 9 |

## Phase log

### 2026-12-01: Phases 1 and 2 (plan, foundations, quick fixes)
Branch: revamp/01-02-foundations
- Added CLAUDE.md (standing brief), this log, and docs/revamp-plan.md (sitemap and page outlines).
- content.py: EMAIL_GENERAL and EMAIL_COLLABS, GA_MEASUREMENT_ID, BOOKING_URL, REDIRECTS, TESTIMONIALS. SOCIALS filled with the three TikToks and YouTube.
- New src/checks.py, run by build.py: placeholder lint (bracketed text, @yourbrand, lorem, TODO, TBD, "Add profile link", em dashes) and a local link check. A failing check stops the deploy. Tested by planting "[test placeholder]": the build failed as intended.
- Redirect pages are written for every REDIRECTS entry (none yet).
- Sample text removed: the home testimonial is hidden until TESTIMONIALS has a real quote; the phone mockup shows @imarcadia and the real 3.3M video numbers; the empty Posit Instagram card is hidden.
- Footer now lists collabs@mintyideas.com for brand collabs and UGC, plus social links.
- Confirmed collabs@mintyideas.com receives mail (it lands in the Tyler@mintyideas.com mailbox).

## Open items
- Tyler's LinkedIn and Substack URLs for SOCIALS.
- Full URLs for the two Posit short links (tiktok.com/t/ZPLNYdqtt and tiktok.com/t/ZPLNYUUTk). Needed in Phase 6.
- GA4 Measurement ID. Needed in Phase 8.
- Assets for Phases 4 and 6: UGC samples, product photos, demos, headshot, creator stats, starting price.
