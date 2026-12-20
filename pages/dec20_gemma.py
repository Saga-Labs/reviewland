"""Best apps to run Gemma on iPhone. EN. Pinku (ours, Saga Ltd.) is the last entry: the list is ordered by
number of ratings and it has only 13.

Search term: "gemma" (App Store search hints, US, 20 Dec 2026: "gemma 4", "google gemma", "gemma ai").
Checked 2026-12-20 (UTC): iTunes lookup (US) for the five apps (name, seller, price, rating, version, date,
minimum iOS and description). What each app does comes only from each listing's own text.
"""

DAY = "2026-12-20"


def src(cc="us"):
    return [
        ("Locally AI by LM Studio (App Store)", f"https://apps.apple.com/{cc}/app/id6741426692"),
        ("Enclave - Local AI Assistant (App Store)", f"https://apps.apple.com/{cc}/app/id6476614556"),
        ("Private LLM - Local AI Chat (App Store)", f"https://apps.apple.com/{cc}/app/id6448106860"),
        ("Google AI Edge Gallery (App Store)", f"https://apps.apple.com/{cc}/app/id6749645337"),
        ("Pinku: Local AI Chat Private LLM (App Store)", f"https://apps.apple.com/{cc}/app/id6754878073"),
    ]


EN = {
    "group": "gemma-apps", "lang": "en", "store": "us", "cover": None,
    "path": "best-apps-run-gemma-iphone/",
    "ct": "rl-gemma-apps",
    "category": "AI",
    "published": DAY, "updated": DAY, "checked": DAY,
    "title": "Best Apps to Run Gemma on iPhone (2026)",
    "h1": "Best apps to run Gemma on iPhone (2026)",
    "description": "Five iPhone apps whose listings say they run Google's Gemma models on the device: which Gemma versions each names, price, rating and what else it does. Checked on the App Store on 20 December 2026.",
    "llms": "Compares five iPhone apps that list Google Gemma models (Locally AI, Enclave, Private LLM, Google AI Edge Gallery and Pinku) by the Gemma versions each listing names, price, rating and version. Checked on the US App Store on 20 December 2026.",
    "answer": [
        "Locally AI by LM Studio (4.7, about 2,200 ratings) and Enclave (4.7, about 1,150) are the best-rated iPhone apps whose listings name Google Gemma among the models they run offline. Google AI Edge Gallery is Google's own app and the one that lists the Gemma 4 family with a Thinking Mode, and Private LLM is a one-time $4.99 purchase that names Gemma 2 and Gemma 3.",
        "If you want the Gemma 4 model to read photos you attach, Pinku lists Gemma 4 E2B for photos, next to Gemma 3 1B and Gemma 3n E2B. Every figure below is from each app's own US App Store listing on 20 December 2026.",
    ],
    "columns": ["App", "Gemma models the listing names", "Price (US)", "Rating (US)", "Best for"],
    "table_note": "Price and rating are from the US App Store as of Dec 20, 2026. \"Free\" means free to download; plan prices are shown only where the listing text states them. The Gemma models each app offers come from each app's own description. Ratings are rounded to one decimal.",
    "apps": [
        {
            "name": "Locally AI by LM Studio", "id": 6741426692, "anchor": "locally-ai",
            "developer": "Element Labs Inc",
            "row": ["Google Gemma 2 and 3, next to Llama 3.2, Qwen 3 and DeepSeek", "Free; plan prices not in the listing", "4.7 (2,179 ratings)", "A simple offline chat with the most ratings"],
            "best_for": "a plain offline chat app with the largest number of ratings.",
            "facts": [
                "The listing says you can run models like Llama, Gemma, Qwen and more on iPhone and iPad, offline, with no login and no data collection, powered by Apple MLX.",
                "It names Llama 3.2, Google Gemma 2 and 3, Qwen 3 and DeepSeek, and says you can chat, analyze images and generate text.",
                "Version 1.67.0 (4 Nov 2026), iOS 18.1 or later, rated 12+.",
            ],
            "limits": "the listing does not name Gemma 4 or state plan prices.",
        },
        {
            "name": "Enclave - Local AI Assistant", "id": 6476614556, "anchor": "enclave",
            "developer": "Piotr Gorzelany",
            "row": ["Google Gemma among hundreds of open models, no version named", "Free; Pro subscription, price not in the listing", "4.7 (1,151 ratings)", "Local models plus optional cloud models and voice chat"],
            "best_for": "mixing offline models with optional cloud models in one app.",
            "facts": [
                "The listing says it runs entirely on your iPhone with no account, no cloud and no data collection, and lists Meta Llama, DeepSeek, Google Gemma, Qwen, Microsoft Phi, Mistral and SmolLM among the models you can download.",
                "It says Pro adds cloud models from Anthropic, OpenAI, Google, xAI and others, and it lists voice chat.",
                "Version 1.79.0 (24 Nov 2026), iOS 27.0 or later, rated 17+.",
            ],
            "limits": "the listing names Gemma without a version, needs iOS 27.0 and is rated 17+.",
        },
        {
            "name": "Private LLM - Local AI Chat", "id": 6448106860, "anchor": "private-llm",
            "developer": "Numen Technologies Limited",
            "row": ["Gemma 2 (2B and 9B based) and Gemma 3 1B based models", "$4.99 one-time purchase", "4.1 (768 ratings)", "A one-time purchase with no subscription"],
            "best_for": "paying once for an offline chat app instead of a subscription.",
            "facts": [
                "The listing says it is available for a one-time purchase with no subscription, with Family Sharing, and runs open-source models with OmniQuant quantization.",
                "It names Llama 2, Llama 3.1 and 3.2, Google Gemma 2 and Gemma 3, Microsoft Phi-3, Mistral 7B, Qwen 2.5 and Qwen 3, StableLM 3B and more, and lists Gemma 2 2B and 9B based models and Gemma 3 1B based models.",
                "Version 1.9.20 (16 Dec 2026), iOS 17.0 or later, rated 12+.",
            ],
            "limits": "it is the only paid-up-front app here, and at 4.1 it has the lowest rating of the four larger apps.",
        },
        {
            "name": "Google AI Edge Gallery", "id": 6749645337, "anchor": "ai-edge-gallery",
            "developer": "Google",
            "row": ["Gemma 4 family with Thinking Mode, plus MedGemma 2, EmbeddingGemma 2 and FunctionGemma", "Free; open source", "4.1 (181 ratings)", "Trying Google's newest Gemma models and demos"],
            "best_for": "trying Google's own Gemma models and on-device demos.",
            "facts": [
                "The listing calls it a destination for running open-source LLMs on your device, fully offline and private.",
                "It lists a Thinking Mode on supported models, starting with the Gemma 4 family, an offline document demo built on MedGemma 2 E4B, Decision Lab on EmbeddingGemma 2, instant media search, and Mobile Actions from a finetune of FunctionGemma 270M.",
                "Version 1.0.19 (17 Dec 2026), iOS 17.0 or later, rated 12+. The seller link is a GitHub repository.",
            ],
            "limits": "it is a gallery of demos and models more than an everyday assistant, and it has 181 ratings at 4.1.",
        },
        {
            "name": "Pinku: Local AI Chat Private LLM", "id": 6754878073, "anchor": "pinku", "ours": True,
            "developer": "Saga Ltd.",
            "row": ["Gemma 3 1B QAT, Gemma 3n E2B and Gemma 4 E2B among 12 open models", "Free to download; Pro (yearly with a free trial, or a one-time purchase) is required to use the models", "4.7 (13 ratings)", "Gemma 4 that reads the photos you attach, on iPhone and Mac"],
            "best_for": "using Gemma 4 on photos, with every chat kept on the device.",
            "facts": [
                "The listing says Pinku runs open-source LLMs on your iPhone and Mac with Apple MLX and works in airplane mode after you download a model once, with no account and no telemetry on your chats.",
                "It lists 12 models, among them Gemma 3 1B QAT (0.8 GB), Gemma 3n E2B (2.6 GB) and Gemma 4 E2B (3.6 GB), and says it only lists the models your device has the memory to run.",
                "It says Gemma 4 E2B reads the photos you attach with Pro, and that you can attach a PDF or text file and ask about it.",
                "Pro is described as required to use the AI models: a yearly subscription with a free trial, or a one-time purchase. Version 1.5.11, 34 languages.",
            ],
            "limits": "it has only 13 ratings and a Pro purchase is needed before any model runs.",
        },
    ],
    "who": [
        "<strong>You want a plain offline chat app with the most ratings:</strong> Locally AI.",
        "<strong>You want local models plus optional cloud models and voice chat:</strong> Enclave.",
        "<strong>You want to pay once and have no subscription:</strong> Private LLM.",
        "<strong>You want to try Google's newest Gemma models and demos:</strong> Google AI Edge Gallery.",
        "<strong>You want Gemma 4 to read photos and PDFs on iPhone and Mac:</strong> Pinku.",
    ],
    "cases": [
        "Chatting with an open model on a plane (all five).",
        "Trying the Gemma 4 family with a Thinking Mode (Google AI Edge Gallery).",
        "Asking about a photo you took without sending it to a server (Pinku).",
        "Paying once instead of every month (Private LLM).",
    ],
    "method": [
        "On 20 December 2026 we searched the US App Store for the phrase the App Store suggests for \"gemma\" and for Google Gemma local apps, kept apps whose own description names Gemma, and looked up five with Apple's lookup data (name, seller, price, rating, version, date, minimum iOS and description).",
        "We did not install or test the apps. What each one does is what its listing says. Apps are ordered by number of ratings, highest first.",
        "Prices are only what a listing's text states. Content and availability change by country and can change after the checked date.",
    ],
    "faq": [
        ("What is Gemma?",
         "Gemma is the name of Google's family of open models. The listings on this page name several: Gemma 2, Gemma 3, Gemma 3n and Gemma 4, plus MedGemma 2, EmbeddingGemma 2 and FunctionGemma 270M in Google's own app."),
        ("Which iPhone app runs Gemma 4?",
         "Google AI Edge Gallery lists a Thinking Mode on supported models starting with the Gemma 4 family, and Pinku lists Gemma 4 E2B (3.6 GB). Locally AI and Private LLM name Gemma 2 and 3 in their listings, and Enclave names Gemma without a version."),
        ("Can I run Gemma on iPhone without internet?",
         "Yes. Locally AI, Enclave, Google AI Edge Gallery and Pinku each say they run models on the device offline, and Pinku says it works in airplane mode after you download a model once. Private LLM's listing describes confidential, offline use."),
        ("Is there a Gemma app for iPhone with no subscription?",
         "Private LLM lists a one-time purchase at $4.99 with no subscription. Pinku's Pro can be bought once or yearly, and Google AI Edge Gallery is listed as free and open source."),
        ("Are Gemma apps free?",
         "Locally AI, Enclave, Google AI Edge Gallery and Pinku are free to download, and Private LLM costs $4.99. Enclave's Pro and Pinku's Pro are paid upgrades, and Pinku needs Pro to run the AI models. The other listings do not state plan prices, so check the payment sheet in each app."),
    ],
    "sources": src("us"),
}

PAGES = [EN]
