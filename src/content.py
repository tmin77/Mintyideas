"""All site copy lives here so it is easy to edit. No em dashes in copy, per brand voice."""

DOMAIN = "https://mintyideas.com"
EMAIL_GENERAL = "Tyler@mintyideas.com"   # consulting, strategy, and general questions
EMAIL_COLLABS = "collabs@mintyideas.com"  # UGC, product content, demos, sponsored posts, gifting, affiliate
EMAIL = EMAIL_GENERAL  # kept so older code paths still work

# GA4 Measurement ID (starts with G-). Filled in Phase 8. Analytics only loads in the prod build.
GA_MEASUREMENT_ID = ""
# Optional booking link for consulting intro calls (Google Calendar appointment page). Leave empty to hide.
BOOKING_URL = ""

# Old path -> new path. The build writes a redirect page at each old path so links never break.
REDIRECTS = {}

# Real quotes only. The testimonial section stays hidden while this list is empty.
# Example shape: {"quote": "...", "name": "...", "title": "...", "company": "..."}
TESTIMONIALS = []
BRAND = "Minty Ideas"
FOUNDER = "Tyler Minear"
CITY, REGION = "Tempe", "AZ"

# Add your profile URLs here (TikTok, LinkedIn, YouTube, Instagram). They feed the footer and schema.
SOCIALS = [
    ("TikTok @imarcadia", "https://www.tiktok.com/@imarcadia"),
    ("TikTok @429toomanytabs", "https://www.tiktok.com/@429toomanytabs"),
    ("TikTok @arcadianail", "https://www.tiktok.com/@arcadianail"),
    ("YouTube", "https://www.youtube.com/@429toomanytabs"),
    ("LinkedIn", "https://www.linkedin.com/in/tylerminear/"),
    ("Substack", "https://substack.com/@429toomanytabs"),
]

SERVICES = [
    {
        "key": "short-form-video-content",
        "kicker": "Short-form video",
        "name": "Short-Form Video Content Creation",
        "short": "Short-form video content",
        "h1": "Short-form video content that <em>holds</em> attention",
        "title": "Short-Form Video Content Creation Services | Minty Ideas",
        "meta": "Short-form video content creation for brands and founders: strategy, hooks, scripts, filming direction, and editing for TikTok, Reels, YouTube Shorts, and LinkedIn.",
        "card": "Scripts, hooks, edits, and a repeatable posting system for TikTok, Reels, YouTube Shorts, and LinkedIn video.",
        "answer": "Short-form video content creation is the planning, scripting, filming, and editing of vertical videos under 90 seconds for TikTok, Instagram Reels, YouTube Shorts, and LinkedIn. Minty Ideas builds short-form video systems for brands and founders: content pillars, hook libraries, scripts, edits, and a posting rhythm your team can keep up.",
        "included": [
            ("Content pillars and series formats", "Three to five recurring formats so you never start from a blank page."),
            ("Hooks and scripts", "Opening lines written to earn the first three seconds, and scripts that pay them off."),
            ("Filming direction", "Shot lists and on-camera coaching, in person or remote, so your team can film with a phone."),
            ("Editing", "Captions, pacing, b-roll, and on-screen text that feel native to each platform."),
            ("Repurposing", "One filming session turned into a batch of cuts for every channel you use."),
            ("Performance reviews", "Monthly read-outs on watch time, completion, shares, and saves, with what to make next."),
        ],
        "for": [
            "Brands that know they need video but have no system for making it every week.",
            "Founders and subject-matter experts who want to become the face of the company.",
            "Teams sitting on webinars, podcasts, or long videos that could become dozens of short clips.",
        ],
        "faqs": [
            ("How long should a short-form video be?", "Most short-form videos land between 15 and 45 seconds. The right length is however long you can hold attention. Completion rate and rewatches matter more than hitting a specific number, so every second needs a reason to be there."),
            ("How often should a brand post short-form video?", "Three to five posts a week per platform is a sustainable starting point for most brands. Consistency over several months beats short bursts of daily posting followed by silence."),
            ("Do I have to be on camera?", "No. Faceless formats such as screen recordings, product demos, voiceovers, and team members on camera all work. A consistent on-camera person does build trust faster, so many clients start faceless and grow into it."),
            ("Can you turn my existing content into short videos?", "Yes. Webinars, podcasts, keynotes, and long YouTube videos are some of the best raw material for short-form clips. I pull the strongest moments, re-hook them, and edit them for each platform."),
        ],
    },
    {
        "key": "tiktok-marketing",
        "kicker": "TikTok",
        "name": "TikTok Marketing and Growth",
        "short": "TikTok growth",
        "h1": "TikTok growth built on <em>community</em>, not luck",
        "title": "TikTok Marketing Consultant for Brands | Minty Ideas",
        "meta": "TikTok marketing consulting and content creation: account strategy, native video, community management, and analytics that grow an engaged TikTok following.",
        "card": "Account strategy, native content, and community management that grows an engaged TikTok following.",
        "answer": "TikTok marketing for brands means building an account the For You feed rewards: native-feeling videos, a clear niche, fast hooks, and real conversation in the comments. Minty Ideas provides TikTok strategy, content creation, and community management to grow an engaged following that turns into customers.",
        "included": [
            ("Account audit and positioning", "What your account is about, who it is for, and why someone should follow it."),
            ("Niche and content pillars", "A focused set of topics that teaches the algorithm who to show you to."),
            ("Trend scouting", "Trends and sounds adapted to your brand, only when they fit."),
            ("Video production", "Scripting, filming direction, and editing in a native TikTok style."),
            ("Community management", "Replying to comments, video replies, and turning questions into new content."),
            ("Analytics", "Watch time, completion rate, shares, saves, and follows per video, reviewed monthly."),
        ],
        "for": [
            "Consumer brands that want to reach new audiences without leaning only on paid ads.",
            "B2B companies whose buyers and practitioners are already scrolling TikTok.",
            "Founders who want a personal brand that brings in customers, hires, and partners.",
        ],
        "faqs": [
            ("How long does it take to grow on TikTok?", "Most accounts need 30 to 60 consistent posts before clear patterns show up in the data. Growth on TikTok is uneven: a few videos usually drive most new followers, so the goal early on is volume, learning, and finding the formats that break out."),
            ("Is TikTok worth it for B2B companies?", "Often, yes. TikTok's audience includes working professionals in nearly every field. Educational videos, behind-the-scenes content, and personality-led videos from founders or employees tend to perform well for B2B brands."),
            ("Which TikTok metrics matter most?", "Watch time and completion rate show whether people stay. Shares and saves show whether the video was worth passing on. Profile visits and follows per video show whether the account itself is worth following. Views alone say very little."),
            ("Do you run TikTok ads?", "My focus is organic growth. I can advise on boosting your best organic posts with Spark Ads and on how organic and paid content should work together."),
        ],
    },
    {
        "key": "linkedin-marketing",
        "kicker": "LinkedIn",
        "name": "LinkedIn Content Strategy and Growth",
        "short": "LinkedIn growth",
        "h1": "LinkedIn content that turns followers into <em>pipeline</em>",
        "title": "LinkedIn Content Strategy and Ghostwriting | Minty Ideas",
        "meta": "LinkedIn content strategy for founders, executives, and B2B brands: ghostwritten posts, native video, carousels, and engagement that grow a professional community.",
        "card": "Founder-led posts, native video, and carousels that grow a professional community and real pipeline.",
        "answer": "LinkedIn content strategy helps founders, executives, and B2B brands grow an engaged professional audience through consistent posts, native video, document carousels, and active engagement. Minty Ideas plans, writes, and produces LinkedIn content in your voice so the right buyers, hires, and partners know who you are.",
        "included": [
            ("Profile optimization", "Headline, about section, and featured links that make visitors follow and reach out."),
            ("Voice and topic strategy", "The three or four themes you will be known for, and the point of view behind each."),
            ("Ghostwriting", "Posts written from short interviews, so they sound like you on your best day."),
            ("Native video and carousels", "Vertical video and document posts designed to be read and saved in the feed."),
            ("Engagement routine", "A daily commenting plan that puts you in front of the right people."),
            ("Company page and advocacy", "How the company page and your team amplify the founder's voice."),
        ],
        "for": [
            "Founders and executives who know LinkedIn matters but never have time to post.",
            "B2B companies that want organic reach to support sales and account-based marketing.",
            "Consultants and service businesses that win work through reputation and referrals.",
        ],
        "faqs": [
            ("Should I post from my personal profile or the company page?", "For most B2B brands, personal profiles reach far more people than company pages. The strongest setup is founder-led content on personal profiles, with the company page and employees sharing and expanding on it."),
            ("How often should I post on LinkedIn?", "Two to four posts a week is enough for most founders and executives to build momentum. Pair that with 15 minutes a day of thoughtful comments on other people's posts, which grows reach faster than posting alone."),
            ("Does video work on LinkedIn?", "Yes. LinkedIn now has a dedicated vertical video feed, and short native videos of people explaining ideas in their own words tend to build trust quickly with a professional audience."),
            ("Can you write LinkedIn posts in my voice?", "Yes. I run short recorded interviews, study how you speak and write, and draft posts for your review. You approve everything before it goes live."),
        ],
    },
    {
        "key": "youtube-growth",
        "kicker": "YouTube",
        "name": "YouTube Channel and Audience Growth",
        "short": "YouTube growth",
        "h1": "A YouTube channel people <em>search</em> for and subscribe to",
        "title": "YouTube Channel Growth Consultant | Minty Ideas",
        "meta": "YouTube channel growth consulting: topic research, titles and thumbnails, retention-focused scripts, and a YouTube Shorts strategy to grow subscribers and watch time.",
        "card": "Channel strategy, titles, thumbnails, and a Shorts pipeline that grows subscribers and watch time.",
        "answer": "YouTube audience growth combines searchable long-form videos with YouTube Shorts that bring new viewers to your channel. Minty Ideas plans channel strategy, topic research, titles and thumbnails, video structure, and a Shorts pipeline to grow subscribers, watch time, and returning viewers.",
        "included": [
            ("Channel audit", "What is working, what is not, and where the opportunity is in your niche."),
            ("Topic research", "Video ideas built on what your audience is already searching for."),
            ("Titles and thumbnails", "Packaging concepts that earn the click without overpromising."),
            ("Retention-focused outlines", "Video structures that keep viewers watching past the first minute."),
            ("YouTube Shorts strategy", "Shorts that introduce new viewers to your long-form library."),
            ("Channel packaging and analytics", "Banner, playlists, and about page, plus monthly reviews of click-through rate, average view duration, and returning viewers."),
        ],
        "for": [
            "Brands and experts with knowledge people actively search for.",
            "Creators who have plateaued and want a clearer strategy.",
            "Companies that want a long-term library of videos that keep bringing in views.",
        ],
        "faqs": [
            ("Should I focus on YouTube Shorts or long-form videos?", "Use both, for different jobs. Shorts are good for discovery and reaching new people. Long-form videos build deeper trust, earn more watch time, and keep getting found through search for years."),
            ("How do I get more YouTube subscribers?", "Make videos on topics your audience already searches for, package them with clear titles and thumbnails, keep viewers watching with a tight structure, and end each video by pointing to the next one. Subscribers follow from consistently useful videos."),
            ("How long does it take to grow a YouTube channel?", "YouTube growth is slower to start than TikTok but tends to compound. Most channels need several months of consistent uploads before search traffic builds. Videos that rank can keep bringing in viewers long after they are published."),
        ],
    },
    {
        "key": "marketing-strategy-consulting",
        "kicker": "Strategy",
        "name": "Marketing Strategy Consulting",
        "short": "Marketing strategy",
        "h1": "Marketing strategy you can <em>actually</em> run",
        "title": "Marketing Strategy Consultant for Small Businesses and B2B | Minty Ideas",
        "meta": "Marketing strategy consulting for small businesses, startups, and B2B teams: positioning, audience, channel mix, content strategy, and campaign plans your team can execute.",
        "card": "Positioning, channel mix, and campaign plans grounded in years of hands-on B2B campaign marketing.",
        "answer": "Marketing strategy consulting helps small businesses, startups, and B2B teams decide who to reach, what to say, and which channels to invest in. Minty Ideas delivers positioning, audience definition, channel mix, content strategy, and campaign plans grounded in hands-on campaign marketing experience, so you leave with a plan your team can run.",
        "included": [
            ("Marketing audit", "A clear-eyed look at your channels, content, data, and spend."),
            ("Audience and positioning", "Who you serve, what they care about, and why you are the better choice."),
            ("Channel prioritization", "Where to focus across organic social, paid media, email, and your website."),
            ("Content strategy and calendar", "Themes, formats, and a realistic publishing plan."),
            ("Campaign planning", "Integrated campaigns, including account-based marketing for B2B teams."),
            ("Measurement", "The few metrics that matter and a simple way to report on them."),
        ],
        "for": [
            "Small businesses and startups that need direction before they spend more.",
            "B2B marketing teams that want an outside perspective on campaigns and content.",
            "Founders who need a fractional marketing lead for a season.",
        ],
        "faqs": [
            ("What is the difference between consulting and done-for-you work?", "Consulting gives you the plan, the priorities, and coaching while your team does the work. Done-for-you means I create and run the content myself. Many clients start with a strategy sprint and then add content creation for the channels that matter most."),
            ("Do you work with B2B companies?", "Yes. My background is in B2B campaign marketing, including account-based marketing, paid media, and marketing automation, so I understand long sales cycles and how content supports pipeline."),
            ("How are strategy engagements structured?", "Most start as a focused strategy sprint over a few weeks. After that, clients can continue with a monthly advisory retainer or fractional support. Every engagement is scoped to your goals and budget."),
        ],
    },
    {
        "key": "website-revamps",
        "kicker": "Websites",
        "name": "Website Revamps with SEO and AEO",
        "short": "Website revamps",
        "h1": "Website revamps that get you <em>found</em>",
        "title": "Website Revamp, SEO and AEO Services | Minty Ideas",
        "meta": "Website revamps for small businesses: clearer messaging, modern design, SEO foundations, and answer engine optimization (AEO) so you show up in Google and AI search.",
        "card": "Clearer messaging, modern design, and SEO and AEO foundations so you show up in Google and AI answers.",
        "answer": "A website revamp updates your site's messaging, design, structure, and search visibility so visitors quickly understand what you do and take action. Minty Ideas rewrites copy, restructures pages, refreshes design, and builds SEO and answer engine optimization (AEO) foundations so your business shows up in Google and in AI tools like ChatGPT, Perplexity, and Google AI Overviews.",
        "included": [
            ("Messaging and copywriting", "Clear headlines and page copy that say what you do and who it is for."),
            ("Site structure", "Navigation and page plans built around how customers search and decide."),
            ("Modern design refresh", "A clean, current look that fits your brand and works well on phones."),
            ("SEO foundations", "Page titles, meta descriptions, internal links, speed, and a sitemap."),
            ("AEO foundations", "Question-led content, FAQ sections, structured data, and an llms.txt file."),
            ("Conversion paths", "Calls to action, contact forms, and booking flows that make the next step obvious."),
        ],
        "for": [
            "Small businesses whose website no longer reflects what they do.",
            "Service providers who are hard to find in Google or AI search.",
            "Teams moving to a new platform such as Squarespace, Webflow, WordPress, or Shopify.",
        ],
        "faqs": [
            ("What is AEO, or answer engine optimization?", "Answer engine optimization (AEO) is the practice of structuring your website so AI assistants and answer engines such as ChatGPT, Perplexity, Claude, and Google AI Overviews can understand your business and cite it in their answers. It builds on SEO with direct, question-led content, FAQ sections, and structured data."),
            ("What is the difference between SEO and AEO?", "SEO helps your pages rank in a list of search results. AEO helps your content get pulled directly into answers. The foundations overlap: clear page topics, fast pages, and structured data. AEO puts extra weight on concise answers to the exact questions customers ask."),
            ("Which website platforms do you work with?", "I work with Squarespace, Webflow, WordPress, Shopify, and custom static sites. If you are choosing a platform, I will recommend the one that fits your budget and how much you want to edit yourself."),
            ("How long does a website revamp take?", "It depends on the number of pages and how much new copy is needed. Most small business sites take a few weeks from kickoff to launch."),
        ],
    },
]

PROCESS = [
    # (word as shown, italic?, image, step name, description)
    ("ideate", False, "rain-ripples", "Brief and strategy", "Brands: we agree on the product story, deliverables, and where the content will run. Teams: I audit your channels, then we set audience, content pillars, and the numbers we track."),
    ("create", True, "liquid-light", "Content and creative", "Hooks, scripts, shoots, and edits. UGC, product photos, and demos for brands. A content system your team can keep up for everyone else."),
    ("share.", False, "amber-glass", "Delivery and growth", "Brands get finished files, ready to post. Teams get publishing, community management, and a monthly read-out on what worked and what to make next."),
]

# Optional headshot filename in src/assets (e.g. "tyler.webp"). Initials show until it is set.
HEADSHOT = ""

# Home page FAQ preview: two questions per offer.
HOME_FAQS = [
    ("Do you make UGC for brands?", "Yes. I make UGC videos, product photos, and demos and tutorials that brands post on their own channels. Send a note through the collab form with your product and what you need."),
    ("Can you feature my product on your channels?", "Yes. I post skincare, beauty, and fragrance on TikTok as @imarcadia, Korean nail art as @arcadianail, and video essays as @429toomanytabs on TikTok and YouTube Shorts. Ask for my media kit through the collab form for audience numbers and rates."),
    ("Can you create the content for us, or only advise?", "Both. Some teams want a strategy and coaching so they can create in-house. Others want done-for-you content. Many use a mix of the two."),
    ("Do you offer one-time projects?", "Yes. Social audits and strategy sprints can be one-time projects. Ongoing growth work usually runs as a monthly retainer, because consistency is what drives results."),
]

GENERAL_FAQS = [
    ("What does Minty Ideas do?", "Minty Ideas is a marketing consultancy that helps brands and founders grow engaged audiences. Services include marketing strategy consulting, short-form video content creation, TikTok, LinkedIn, and YouTube growth, and website revamps with SEO and AEO."),
    ("Who runs Minty Ideas?", "Minty Ideas was founded by Tyler Minear, a campaign marketer with a background in B2B marketing, including account-based marketing, paid media, and marketing automation, and hands-on experience growing audiences on TikTok, LinkedIn, and YouTube."),
    ("Where is Minty Ideas based?", "Minty Ideas is based in Tempe, Arizona, and works with clients remotely across the United States."),
    ("What kinds of clients do you work with?", "Small businesses, startups, founders, creators, and B2B marketing teams. The common thread is wanting to build an audience that actually engages, not just a follower count."),
    ("Which platforms do you specialize in?", "TikTok, LinkedIn, and YouTube, including YouTube Shorts. Short-form video made for these platforms can also be adapted for Instagram Reels."),
    ("Can you create the content for us, or only advise?", "Both. Some clients want a strategy and coaching so their team can create in-house. Others want done-for-you content creation. Many use a mix of the two."),
    ("Do you offer one-time projects?", "Yes. Strategy sprints, channel audits, and website revamps can be one-time projects. Content creation and growth work usually runs as a monthly retainer, because consistency is what drives results."),
    ("Can I see examples of your work?", "Yes. The Work page shows viral TikToks from Tyler's personal account and brand content for Posit PBC across TikTok, Instagram, YouTube, and LinkedIn."),
    ("How much does it cost to work with Minty Ideas?", "Pricing depends on scope, platforms, and how much content is involved. After a short intro call, you get a written proposal with clear deliverables and pricing."),
    ("How do you measure success?", "We agree on metrics up front. For social growth that usually means engagement rate, watch time, shares, saves, follower growth, and leads or sales attributed to content. For websites it means search visibility, traffic, and conversions."),
    ("How do I get started?", "Send a note through the contact form or email Tyler@mintyideas.com with what you are working on. You will hear back within two business days to set up an intro call."),
]

# ---------------- WORK / PORTFOLIO ----------------
# Paste a video or post URL into "url" and rebuild. Leave "url" empty to show a placeholder slot.
# Supported: TikTok video links, YouTube (watch, youtu.be, or /shorts/) links, Instagram reel/post links,
# LinkedIn post links (or the URL from LinkedIn's "Embed this post" option, which is the most reliable).
# "stat" is the proof line shown on the card, e.g. "2.4M views" or "310K likes".
WORK_VIDEOS = [
    # group: "personal" (@imarcadia), "spiritual", or "brand" (Posit). Stats are raw numbers; the site formats them.
    # "title" is optional: add a few words about each video and it shows on the card.
    # Short links (tiktok.com/t/...) open the video on TikTok. Full links (tiktok.com/@handle/video/123...)
    # also play right on the page. Run `python3 resolve_links.py` once to convert short links automatically.
    {"group": "personal", "platform": "tiktok", "account": "@imarcadia", "url": "https://www.tiktok.com/@imarcadia/video/7306933479353175326", "title": "", "views": 3_300_000, "likes": 292_700, "comments": 1336, "featured": True},
    {"group": "personal", "platform": "tiktok", "account": "@imarcadia", "url": "https://www.tiktok.com/@imarcadia/video/7512230746132614430", "title": "", "views": 107_400, "likes": 5424, "comments": 122, "featured": True},
    {"group": "personal", "platform": "tiktok", "account": "@imarcadia", "url": "https://www.tiktok.com/@imarcadia/video/7512900217310629150", "title": "", "views": 107_000, "likes": 1571, "comments": 73},
    {"group": "personal", "platform": "tiktok", "account": "@imarcadia", "url": "https://www.tiktok.com/@imarcadia/video/7426130791517785387", "title": "", "views": 88_200, "likes": 1177, "comments": 39},
    {"group": "personal", "platform": "tiktok", "account": "@imarcadia", "url": "https://www.tiktok.com/@imarcadia/video/7423521777474604331", "title": "", "views": 53_800, "likes": 3329, "comments": 39},
    {"group": "personal", "platform": "tiktok", "account": "@imarcadia", "url": "https://www.tiktok.com/@imarcadia/video/7406042487451651358", "title": "", "views": 10_500, "likes": 193, "comments": 11},
    {"group": "spiritual", "platform": "tiktok", "account": "@selfspiritualcrystals", "url": "https://www.tiktok.com/@selfspiritualcrystals/video/7263299594530901294", "title": "", "views": 22_500, "likes": 2753, "comments": 72},
    {"group": "brand", "platform": "tiktok", "account": "@posit_pbc", "url": "https://www.tiktok.com/@posit_pbc/video/7351841687938895147", "title": "", "views": 275_900, "likes": 19_900, "comments": 144, "featured": True},
    {"group": "brand", "platform": "tiktok", "account": "@posit_pbc", "url": "https://www.tiktok.com/@posit_pbc/photo/7440161825683115310", "title": "", "views": 164_200, "likes": 9716, "comments": 17},
    {"group": "brand", "platform": "tiktok", "account": "@posit_pbc", "url": "https://www.tiktok.com/@posit_pbc/video/7350383179997531434", "title": "", "views": 128_000, "likes": 5798, "comments": 67, "featured": True},
    {"group": "brand", "platform": "tiktok", "account": "@posit_pbc", "url": "https://www.tiktok.com/@posit_pbc/video/7358584984447274282", "title": "", "views": 38_300, "likes": 1933, "comments": 7},
    {"group": "brand", "platform": "tiktok", "account": "@posit_pbc", "url": "https://www.tiktok.com/@posit_pbc/video/7434378117482876191", "title": "", "views": 33_500, "likes": 1449, "comments": 18},
    {"group": "brand", "platform": "tiktok", "account": "@posit_pbc", "url": "https://www.tiktok.com/@posit_pbc/video/7413572423108316446", "title": "", "views": 28_200, "likes": 1405, "comments": 12},
    {"group": "brand", "platform": "tiktok", "account": "@posit_pbc", "url": "https://www.tiktok.com/@posit_pbc/video/7374215469206719786", "title": "", "views": 22_100, "likes": 1309, "comments": 11},
    {"group": "brand", "platform": "tiktok", "account": "@posit_pbc", "url": "https://www.tiktok.com/t/ZPLNYdqtt/", "title": "", "views": 7923, "likes": 164, "comments": 4},
    {"group": "brand", "platform": "tiktok", "account": "@posit_pbc", "url": "https://www.tiktok.com/@posit_pbc/video/7431351421804760350", "title": "", "views": 4762, "likes": 260, "comments": 3},
    {"group": "brand", "platform": "tiktok", "account": "@posit_pbc", "url": "https://www.tiktok.com/t/ZPLNYUUTk/", "title": "", "views": 2200, "likes": 139, "comments": 10},
]

BRAND_CHANNELS = [
    ("TikTok", "@posit_pbc", "https://www.tiktok.com/@posit_pbc"),
    ("Instagram", "Posit PBC", None),  # paste the Instagram profile URL here
    ("YouTube", "Posit PBC", "https://www.youtube.com/channel/UC3xfbCMLCw1Hh4dWop3XtHg"),
    ("LinkedIn", "Posit PBC", "https://www.linkedin.com/company/posit-software"),
]
BRAND_NOTE = "Created as part of the Posit marketing team."
