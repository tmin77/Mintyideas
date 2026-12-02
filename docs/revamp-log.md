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
- content.py: EMAIL_GENERAL and EMAIL_COLLABS, GA_MEASUREMENT_ID, BOOKING_URL, REDIRECTS, TESTIMONIALS. SOCIALS filled with the three TikToks, YouTube, LinkedIn, and Substack.
- New src/checks.py, run by build.py: placeholder lint (bracketed text, @yourbrand, lorem, TODO, TBD, "Add profile link", em dashes) and a local link check. A failing check stops the deploy. Tested by planting "[test placeholder]": the build failed as intended.
- Redirect pages are written for every REDIRECTS entry (none yet).
- Sample text removed: the home testimonial is hidden until TESTIMONIALS has a real quote; the phone mockup shows @imarcadia and the real 3.3M video numbers; the empty Posit Instagram card is hidden.
- Footer now lists collabs@mintyideas.com for brand collabs and UGC, plus social links.
- Confirmed collabs@mintyideas.com receives mail (it lands in the Tyler@mintyideas.com mailbox).

### 2026-12-02: Phase 3 (nav, mobile menu, footer, home page)
Branch: revamp/03-home
- Nav: Work, Brand content, Collabs, Consulting, About, plus "Get in touch". Items appear once their page exists. Until Phase 5, Consulting points at /services/. Until Phase 4, Brand content and Collabs are hidden and "Pitch a collab" goes to /contact/.
- Mobile menu: a Menu button opens a full-width panel. Focus moves to the first link, Esc closes it and returns focus to the button. Without JavaScript the links wrap under the logo. The sideways-scrolling strip is gone.
- Footer: brand blurb for both offers, both inboxes labeled, Work with me, About, and Follow columns.
- Home: new hero copy and two buttons (Pitch a collab, Get strategy help); proof line computed from WORK_VIDEOS; a two-half offers section (brands on dark, teams on paper); 4 featured videos flagged in content.py; process steps reworded for both offers; about copy covers both audiences; HOME_FAQS (2 per offer); closing call to action with both paths and both emails.
- Removed from home: the six-service grid, the platform strip, the Results stat cards (the proof line replaces them), and "The approach" (hook, payoff, loop). Reuse that section on /content/ or /consulting/.
- New content.py fields: HEADSHOT (initials show until set), HOME_FAQS, "featured" on work items.
- Checked at 375px and 1280px: no horizontal scroll, menu opens, focuses, and closes on Esc.

## Open items
- Full URLs for the two Posit short links (tiktok.com/t/ZPLNYdqtt and tiktok.com/t/ZPLNYUUTk). Needed in Phase 6.
- GA4 Measurement ID. Needed in Phase 8.
- Headshot (set HEADSHOT in content.py) and a short UGC clip for the hero phone, if Tyler wants one.
- Assets for Phases 4 and 6: UGC samples, product photos, demos, headshot, creator stats, starting price.
