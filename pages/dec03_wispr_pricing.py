"""Wispr Flow pricing in 2026: a pricing guide plus a ranking of cheaper ways to dictate, by yearly cost. EN.
Checked 2026-12-03: Apple lookup (US) for name, version, rating and ratings count of every app named; US App Store pages for the in-app purchase prices (Wispr Flow, Superwhisper,
Voice to Text, Spokenly, Aqua Voice, Willow, Typeless); wisprflow.ai/pricing and the Wispr help article "Flow plans and what's included" for plans, free limits, trials, billing and cancelling;
superwhisper.com/docs/billing/plans.md, spokenly.app/pricing and tryvoiceink.com for their own plans.
Checked 2026-12-01 and not rechecked on 3 Dec: VoiceInk's iPhone app being in beta.
Left out: Willow and Typeless ($143.99 a year on the App Store, the same as Wispr Flow), MacWhisper (USD price not verified), Handy (no phone app). No quality or accuracy test.
Voice to Text: ours (seller Saga Ltd.); only claims from the fact sheet; offline use only on iPhone and attributed to the maker's 4 Dec 2026 test (not tested on Mac); nothing about ratings or being the cheapest."""

DAY = "2026-12-03"


def app(name, i, anchor, dev, rating, ver, price, free, runs, best, facts, limits, url=None):
    shown = "New" if not rating or rating[1] == 0 else f"{rating[0]:.1f} ({rating[1]:,})"
    a = {"ours": name.startswith("Voice to Text"), "name": name, "id": i, "anchor": anchor, "developer": dev, "best_for": best, "facts": facts, "limits": limits,
         "row": [price, free, runs, ver, shown]}
    if rating and rating[1] > 0:
        a["rating"] = rating
    if url:
        a["url"] = url
    return a


APPS = [
    {"name": "Apple Dictation (built into iPhone and Mac)", "id": None, "anchor": "apple-dictation", "url": "https://support.apple.com/guide/iphone/dictate-text-iph2c0651d2/ios",
     "best_for": "light use, and anyone who wants to pay nothing and install nothing.",
     "facts": ["It is part of iPhone and Mac and costs nothing. On iPhone, Apple says it runs on the device in many languages, so no internet is needed."],
     "limits": "a system feature with no store data to check, and we did not test it against the paid apps.",
     "row": ["$0", "Everything", "On the device (iPhone)", "Built in", "n/a"]},
    app("Spokenly: Audio to Text AI app", 6740315592, "spokenly", "Vadim Akhmerov", (4.35294, 85), "1.16.12", "$0",
        "Unlimited on-device dictation", "On the device free; cloud on Pro",
        "free unlimited on-device dictation on iPhone, Mac, Windows, Linux and Android.",
        ["On-device models are free with no word cap, says its pricing page. Local+ is $39 once.", "Pro adds cloud models and AI cleanup: $12 a month billed yearly on its site, $143.99 a year on the App Store."],
        "cloud models and AI cleanup need Pro, which costs about the same as Wispr Flow, or Local+ with your own API keys."),
    app("Superwhisper", 6471464415, "superwhisper", "SuperUltra, Inc.", (4.37962, 864), "3.7", "$0 (Pro $84.99)",
        "Unlimited local Whisper, up to 2 modes, no AI", "Device, or cloud on Pro",
        "free on-device dictation, with a lifetime option if you later want more.",
        ["Free gives unlimited dictation with local Whisper models. Pro is $8.49 a month, $84.99 a year or $249.99 once, for all your devices."],
        "the free plan has no AI processing, and its App Store listing says iOS 26 or later."),
    app("VoiceInk: AI Dictation", 6751431158, "voiceink", "Prakash Joshi", (4.28571, 42), "1.40", "$25 once (Mac)",
        "7-day trial", "On the device, or cloud with your own keys",
        "a one-time payment, if you dictate on a Mac.",
        ["One time: $25 for 1 Mac, $39 for 2, $49 for 3, with a 7-day trial. Open source (GPLv3). Needs macOS 15 or later."],
        "Mac first: its iPhone app was in beta on 1 December."),
    app("Voice to Text Keyboard & Notes", 6834709098, "speakboard", "Saga Ltd.", None, "1.0", "$29.99",
        "1,500 words a week on iPhone, 3,000 on Mac", "On the iPhone or Mac itself",
        "plain dictation on iPhone and Mac for $29.99 a year, turned into text on the device.",
        ["Pro is $5.99 a month or $29.99 a year, unlimited words, with a 3-day trial on the yearly plan only.",
         "The audio is not sent to a server (the app does contact servers for sign-in, purchases and the one-time model download). More than 25 languages. Nothing under \"Data Used to Track You\" on its privacy label.",
         "On iPhone, after the one-time download of the speech model, Voice to Text dictates without internet, in airplane mode too. Saga Labs, which makes Voice to Text, tested it on an iPhone on December 4, 2026 (App Store version 1.0)."],
        "no AI rewriting, writing styles or snippets (the Mac app removes \"um\" and \"uh\"), and far fewer languages than Wispr Flow. The keyboard needs Full Access, and the first dictation of each session opens the Voice to Text app to switch the microphone on. iPhone and Mac only. No ratings yet."),
    app("Aqua Voice: AI Dictation", 6759074969, "aqua-voice", "Aqua Voice, Inc.", (4.42017, 119), "1.1.18", "$119 (App Store)",
        "2,000 words and your first 3 meetings", "Cloud",
        "cloud dictation for less than Wispr Flow.",
        ["Pro is $12.99 a month or $119 a year on the App Store. Its pricing page lists 2,000 free words and your first 3 meetings."],
        "speech goes to the cloud, and the listing says iOS 26 or later."),
]

PLANS = """<h2 id="plans">Wispr Flow plans and prices</h2>
<div class="scroll"><table>
<thead><tr><th>Plan</th><th>Price (US)</th><th>What you get</th></tr></thead>
<tbody>
<tr><td>Free</td><td>$0</td><td>Limited dictation in any app and language. On Mac and Windows, 2,000 words a week at full speed, then slower, up to a hard limit of 5,000. On iPhone and Android, a weekly limit with no number published.</td></tr>
<tr><td>Pro, monthly</td><td>$15 a month (website and App Store)</td><td>Unlimited dictation, priority support, early access to new features.</td></tr>
<tr><td>Pro, yearly</td><td>$144 a year on the website ($12 a month equivalent); $143.99 on the App Store</td><td>The same as monthly Pro, 20% cheaper.</td></tr>
<tr><td>Pro, weekly</td><td>$4.49 a week (App Store only)</td><td>The same as Pro. A full year adds up to about $233 (our arithmetic).</td></tr>
<tr><td>Student</td><td>50% off. On the App Store: $7.49 a month or $72.00 a year</td><td>The same as Pro. Educators get 40% off and non-profits a discounted rate.</td></tr>
<tr><td>Teams (Growth)</td><td>Per user: $23 a month or $216 a year ($18 a month equivalent), dictation only. $33 a month or $312 a year with Notetaker.</td><td>Everything in Pro plus SAML SSO, usage reporting, member administration and HIPAA controls.</td></tr>
<tr><td>Enterprise</td><td>Custom, through sales</td><td>Everything in Growth plus SCIM and managed deployment.</td></tr>
</tbody></table></div>
<p class="note">From Wispr's pricing page and help article, and the US App Store listing, read on 3 December 2026. Prices differ by region.</p>
<h2 id="free-limit">The Wispr Flow free plan limit</h2>
<p>On Mac and Windows you get a 2,000-word allowance each week. After that Flow slows down until the weekly reset (Sunday, 12 a.m. Pacific). At 5,000 words it stops until the reset, unless you upgrade.</p>
<p>On iPhone and Android the limit is weekly too, but Wispr publishes no number. It says mobile limits differ between accounts and can change, and the app shows your words remaining.</p>
<h2 id="trial-lifetime">Trial, discounts and lifetime</h2>
<p>Wispr says default trials last 14 days, and referral trials 30. Students get 50% off Pro, educators 40%, and non-profits a discounted rate.</p>
<p>There is no Wispr Flow lifetime plan: neither its pricing page nor its plans article lists one. To pay once, see Superwhisper, Spokenly and VoiceInk below.</p>
<h2 id="cancel">How to cancel Wispr Flow</h2>
<ul>
<li><strong>App Store subscription:</strong> on your iPhone, open Settings, tap your name, then Subscriptions, and choose Wispr Flow. Wispr says App Store purchases must be managed on an iPhone or iPad.</li>
<li><strong>Web (card) subscription:</strong> in the desktop app, open Settings, then Plans and Billing. Select Manage plan on the Pro tile and cancel in the billing portal. You keep Pro until the end of the period you paid for.</li>
</ul>
<h2 id="worth-it">Is Wispr Flow worth it?</h2>
<p><strong>It is worth paying for if</strong> you need Windows or Android, since Wispr runs on Mac, Windows, iPhone and Android. It also fits if you want AI editing (it removes filler words, formats text, and offers writing styles, a personal dictionary and snippets), more than 100 languages, or team controls: Wispr says it is SOC 2 Type 2 and supports HIPAA.</p>
<p><strong>You can pay less if</strong> you only dictate on iPhone and Mac and want plain text. Light users under 2,000 words a week on a Mac may never leave the free plan.</p>
<p>One difference to weigh: Wispr says transcription always happens in the cloud. To be fair, it has zero data retention agreements with its AI providers and lets you opt out of model training. Wispr's help pages also say an internet connection is required. On iPhone, after the one-time download of the speech model, Voice to Text, by contrast, dictates without internet, in airplane mode too. Saga Labs, which makes Voice to Text, tested it on an iPhone on December 4, 2026 (App Store version 1.0).</p>
<h2 id="cheaper">Cheaper ways to dictate, ranked by yearly cost</h2>
<p>Ranked by the least you can pay for a year in the US, free options first.</p>
"""

PAGES = [{
    "group": "wispr-flow-pricing", "lang": "en", "store": "us", "path": "wispr-flow-pricing-iphone-mac/", "ct": "rl-wispr-pricing",
    "category": "ProductivityApplication", "os": "iOS, macOS", "published": DAY, "updated": DAY, "checked": DAY, "cover": None,
    "kicker": "Pricing guide · 6 cheaper options",
    "title": "Wispr Flow Pricing in 2026: Plans, Limits and Whether It Is Worth It",
    "h1": "Wispr Flow pricing in 2026: plans, limits and whether it is worth it",
    "description": "Wispr Flow costs $15 a month or $144 a year. Plans, the free plan's weekly word limit, student discount, lifetime, how to cancel, and six cheaper ways to dictate, checked 3 December 2026.",
    "llms": "Wispr Flow pricing on 3 December 2026: Free, Pro $15 a month or $144 a year, Student, Teams, Enterprise; free plan limits; trial; no lifetime plan; how to cancel. Six cheaper dictation options by yearly cost: Apple Dictation, Spokenly, Superwhisper, VoiceInk, Voice to Text, Aqua Voice. No quality test.",
    "link_label": "Source page", "hide_from_related": True,
    "answer": [
        "Wispr Flow Pro costs $15 a month or $144 a year on Wispr's website, and $15.00 a month or $143.99 a year on the US App Store, which also sells a $4.49 weekly plan. The free plan gives 2,000 words a week at full speed on Mac and Windows, then slows down until a hard stop at 5,000. On iPhone and Android the weekly limit has no published number.",
        "Pay for Pro if you need Windows or Android, AI editing, more than 100 languages or team controls. For plain dictation on iPhone and Mac, cheaper options are below, from free to $119 a year.",
    ],
    "context_html": PLANS,
    "columns": ["App", "Cost per year (US)", "Free option", "Speech to text runs", "Version", "Rating (US)"],
    "table_note": "Checked on 3 December 2026 with Apple's US lookup data and the US App Store listings, plus each vendor's own plans page. Wispr Flow itself, per its App Store page: version 2.0.7, 4.8 from 20,964 ratings.",
    "apps": APPS,
    "who": [
        "<strong>Pay nothing:</strong> Apple Dictation, Spokenly or Superwhisper's free plan.",
        "<strong>Plain dictation on iPhone and Mac for about $30 a year:</strong> Voice to Text, within the limits above.",
        "<strong>Windows, Android, AI editing, many languages, compliance:</strong> Wispr Flow.",
    ],
    "cases": [
        "A team that needs SSO and HIPAA controls: Wispr Growth.",
    ],
    "method": [
        "On 3 December 2026 we read Apple's US lookup data and App Store listings, Wispr's pricing page and plans article, and the plans pages of Superwhisper, Spokenly and VoiceInk. We tested no app, so we claim nothing about accuracy or speed.",
        "VoiceInk's iPhone beta status dates from 1 December. Left out: Willow and Typeless (the same $143.99 a year), MacWhisper (US price not verified), Handy (no phone app).",
    ],
    "faq": [
        ("How much is Wispr Flow?", "Pro is $15 a month or $144 a year on Wispr's website, and $15.00, $143.99 or $4.49 a week on the US App Store (3 December 2026)."),
        ("What is the Wispr Flow free plan limit?", "On Mac and Windows, 2,000 words a week at full speed, then slower, up to 5,000. On iPhone and Android, no number is published."),
        ("Does Wispr Flow have a student discount?", "Yes. Students get 50% off Pro ($72.00 a year on the App Store), educators 40%."),
        ("Is there a Wispr Flow lifetime plan?", "No. Superwhisper ($249.99), Spokenly ($39) and VoiceInk ($25 to $49, Mac) sell one-time plans."),
        ("How do I cancel Wispr Flow?", "App Store: Settings, your name, Subscriptions. Web: Settings, Plans and Billing in the desktop app, then Manage plan."),
        ("Is Wispr Flow worth it?", "Yes if you need Windows or Android, AI editing, over 100 languages or team controls. For plain dictation on iPhone and Mac, a cheaper option may do."),
    ],
    "sources": [
        ("Wispr Flow pricing", "https://wisprflow.ai/pricing"),
        ("Flow plans and what's included (Wispr Flow Help Center)", "https://docs.wisprflow.ai/articles/9559327591-flow-plans-and-what-s-included"),
        ("Wispr Flow (App Store)", "https://apps.apple.com/us/app/id6497229487"),
        ("Superwhisper: Plans and pricing", "https://superwhisper.com/docs/billing/plans.md"),
        ("Spokenly: pricing", "https://spokenly.app/pricing"),
        ("VoiceInk", "https://tryvoiceink.com"),
        ("Voice to Text Keyboard & Notes (App Store)", "https://apps.apple.com/us/app/id6834709098"),
        ("Aqua Voice (App Store)", "https://apps.apple.com/us/app/id6759074969"),
        ("Dictate text on iPhone (Apple Support)", "https://support.apple.com/guide/iphone/dictate-text-iph2c0651d2/ios"),
    ],
}]
