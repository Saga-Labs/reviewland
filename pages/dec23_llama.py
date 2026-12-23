"""Best apps to run Llama on iPhone. EN. Pinku (ours, Saga Ltd.) is the last entry: the list is ordered by
number of ratings and it has only 13.

Search term: "llama 3" (App Store search hints, US, 23 Dec 2026: "llama 3.1", "llama 3").
Checked 2026-12-23 (UTC): iTunes lookup (US) for the five apps (name, seller, price, rating, version, date,
minimum iOS and description). What each app does comes only from each listing's own text.
"""

DAY = "2026-12-23"


def src(cc="us"):
    return [
        ("Locally AI by LM Studio (App Store)", f"https://apps.apple.com/{cc}/app/id6741426692"),
        ("Enclave - Local AI Assistant (App Store)", f"https://apps.apple.com/{cc}/app/id6476614556"),
        ("Private LLM - Local AI Chat (App Store)", f"https://apps.apple.com/{cc}/app/id6448106860"),
        ("Reins: for Ollama & LM Studio (App Store)", f"https://apps.apple.com/{cc}/app/id6739738501"),
        ("Pinku: Local AI Chat Private LLM (App Store)", f"https://apps.apple.com/{cc}/app/id6754878073"),
    ]


EN = {
    "group": "llama-apps", "lang": "en", "store": "us", "cover": None,
    "path": "best-apps-run-llama-iphone/",
    "ct": "rl-llama-apps",
    "category": "AI",
    "published": DAY, "updated": DAY, "checked": DAY,
    "title": "Best Apps to Run Llama on iPhone (2026)",
    "h1": "Best apps to run Llama on iPhone (2026)",
    "description": "Five iPhone apps whose listings say they run Meta's Llama models: which Llama versions each names, whether they run offline or through a server, price, rating and version. Checked on the App Store on 23 December 2026.",
    "llms": "Compares five iPhone apps that list Meta Llama models (Locally AI, Enclave, Private LLM, Reins and Pinku) by the Llama versions each listing names, offline or server use, price, rating and version. Checked on the US App Store on 23 December 2026.",
    "answer": [
        "Locally AI by LM Studio (4.7, about 2,200 ratings) and Enclave (4.7, about 1,150) are the best-rated iPhone apps whose listings name Meta's Llama among the models they run offline. Private LLM is a one-time $4.99 purchase that names Llama 3.2, Llama 3.1 and Llama 2, and Reins runs Llama through your own Ollama or LM Studio server or on the device.",
        "If you want to see each Llama size and its download before you pick, Pinku lists Llama 3.2 1B (0.7 GB) and Llama 3.2 3B (1.8 GB) next to ten other open models. Every figure below is from each app's own US App Store listing on 23 December 2026.",
    ],
    "columns": ["App", "Llama models the listing names", "Price (US)", "Rating (US)", "Best for"],
    "table_note": "Price and rating are from the US App Store as of Dec 23, 2026. \"Free\" means free to download; plan prices are shown only where the listing text states them. The Llama models each app offers come from each app's own description. Ratings are rounded to one decimal.",
    "apps": [
        {
            "name": "Locally AI by LM Studio", "id": 6741426692, "anchor": "locally-ai",
            "developer": "Element Labs Inc",
            "row": ["Llama 3.2, next to Gemma 2 and 3, Qwen 3 and DeepSeek", "Free; plan prices not in the listing", "4.7 (2,197 ratings)", "A simple offline chat with the most ratings"],
            "best_for": "a plain offline chat app with the largest number of ratings.",
            "facts": [
                "The listing says you can run models like Llama, Gemma, Qwen and more on iPhone and iPad, offline, with no login and no data collection, powered by Apple MLX.",
                "It names Llama 3.2 in its model list, next to Google Gemma 2 and 3, Qwen 3 and DeepSeek.",
                "Version 1.67.0 (4 Nov 2026), iOS 18.1 or later, rated 12+.",
            ],
            "limits": "the listing names Llama 3.2 only, with no sizes, and does not state plan prices.",
        },
        {
            "name": "Enclave - Local AI Assistant", "id": 6476614556, "anchor": "enclave",
            "developer": "Piotr Gorzelany",
            "row": ["Meta Llama among hundreds of open models, no version named", "Free; Pro subscription, price not in the listing", "4.7 (1,151 ratings)", "Local models plus optional cloud models and voice chat"],
            "best_for": "mixing offline models with optional cloud models in one app.",
            "facts": [
                "The listing says it runs entirely on your iPhone with no account, no cloud and no data collection, and lists Meta Llama first among the model families you can run on the device, next to DeepSeek, Google Gemma, Qwen, Microsoft Phi, Mistral and SmolLM.",
                "It says Pro adds cloud models from Anthropic, OpenAI, Google, xAI and others, and it lists on-device voice chat and attaching PDFs, text files, images and source code.",
                "Version 1.79.0 (24 Nov 2026), iOS 27.0 or later, rated 17+.",
            ],
            "limits": "the listing names Llama without a version, needs iOS 27.0 and is rated 17+.",
        },
        {
            "name": "Private LLM - Local AI Chat", "id": 6448106860, "anchor": "private-llm",
            "developer": "Numen Technologies Limited",
            "row": ["Llama 3.2 1B and 3B, Llama 3.1 8B and Llama 2, next to Phi, Mistral 7B, Gemma and Qwen", "$4.99 one-time purchase", "4.1 (770 ratings)", "A one-time purchase with no subscription and the longest Llama list"],
            "best_for": "paying once and choosing among several Llama generations.",
            "facts": [
                "The listing says it is available for a one-time purchase with no subscription, with Family Sharing, and runs open-source models with OmniQuant quantization.",
                "It names models from Llama 2, Llama 3.2 and Llama 3.1, and lists Llama 3.1 8B based models and Llama 3.2 1B and 3B based models among its supported families, next to Phi 4, Mistral 7B, Gemma, Qwen and DeepSeek R1 Distill.",
                "Version 1.9.20 (16 Dec 2026), iOS 17.0 or later, rated 12+.",
            ],
            "limits": "it is the only paid-up-front app here, and at 4.1 it has the lowest rating of the four larger apps.",
        },
        {
            "name": "Reins: for Ollama & LM Studio", "id": 6739738501, "anchor": "reins",
            "developer": "Ibrahim Cetin",
            "row": ["Llama among Gemma, Qwen and others, through your server or on the device", "Free; plan prices not in the listing", "4.6 (365 ratings)", "A chat front end for your own Ollama or LM Studio server"],
            "best_for": "running larger Llama models on a computer you own and chatting from the phone.",
            "facts": [
                "The listing says it connects to your Ollama, LM Studio or any OpenAI-compatible server and also runs models on the device with no server required.",
                "It names Gemma, Qwen, Llama and more, and lists tools, web search, per-chat system prompts and settings such as temperature and context size.",
                "Version 2.4.1 (19 Dec 2026), iOS 17.0 or later, rated 4+.",
            ],
            "limits": "the listing names Llama without a version, and the server route needs a computer running Ollama or LM Studio.",
        },
        {
            "name": "Pinku: Local AI Chat Private LLM", "id": 6754878073, "anchor": "pinku", "ours": True,
            "developer": "Saga Ltd.",
            "row": ["Llama 3.2 1B (0.7 GB) and 3B (1.8 GB), among 12 open models", "Free to download; Pro (yearly with a free trial, or a one-time purchase) is required to use the models", "4.7 (13 ratings)", "Llama 3.2 sizes with download sizes shown, on iPhone and Mac"],
            "best_for": "picking a Llama size to fit your phone's memory, with every chat kept on the device.",
            "facts": [
                "The listing says Pinku runs open-source LLMs on your iPhone and Mac with Apple MLX and works in airplane mode after you download a model once, with no account and no telemetry on your chats.",
                "It lists Llama 3.2 1B (0.7 GB) and Llama 3.2 3B (1.8 GB) among 12 open models that also include Qwen3, Gemma, LFM2.5 and SmolLM3, and says it only lists the models your device has enough memory to run.",
                "It says you can attach a PDF or text file and ask about it.",
                "Pro is described as required to use the AI models: a yearly subscription with a free trial, or a one-time purchase. Version 1.5.11, 34 languages, rated 17+.",
            ],
            "limits": "it has only 13 ratings, lists two Llama models, and a Pro purchase is needed before any model runs.",
        },
    ],
    "who": [
        "<strong>You want a plain offline chat app with the most ratings:</strong> Locally AI.",
        "<strong>You want local models plus optional cloud models and voice chat:</strong> Enclave.",
        "<strong>You want to pay once and have the most Llama generations:</strong> Private LLM.",
        "<strong>You already run Ollama or LM Studio on a computer:</strong> Reins.",
        "<strong>You want to see each Llama 3.2 size and its download before you pick, on iPhone and Mac:</strong> Pinku.",
    ],
    "cases": [
        "Chatting with an open model on a plane (all apps except the server route of Reins).",
        "Choosing a smaller Llama model for an older phone (Pinku, Private LLM).",
        "Trying Llama 3.1 8B rather than a 1B or 3B model (Private LLM).",
        "Chatting from the phone with a bigger Llama model on your own computer (Reins).",
    ],
    "method": [
        "On 23 December 2026 we searched the US App Store for the phrase the App Store suggests for \"llama 3\" and for Llama local apps, kept apps whose own description names Llama, and looked up five with Apple's lookup data (name, seller, price, rating, version, date, minimum iOS and description).",
        "We did not install or test the apps. What each one does is what its listing says. Apps are ordered by number of ratings, highest first.",
        "Prices are only what a listing's text states. Content and availability change by country and can change after the checked date.",
    ],
    "faq": [
        ("What is Llama?",
         "Llama is the name of Meta's family of open models. The listings on this page name Llama 2, Llama 3.1 and Llama 3.2 in 1B, 3B and 8B sizes, and some name Llama without a version."),
        ("Which iPhone app lists the most Llama models?",
         "Private LLM names Llama 2, Llama 3.1 8B and Llama 3.2 1B and 3B. Pinku lists Llama 3.2 1B and 3B with their download sizes, and Locally AI names Llama 3.2."),
        ("Can I run Llama on iPhone without internet?",
         "Yes. Locally AI, Enclave and Pinku each say they run models on the device offline, and Pinku says it works in airplane mode after you download a model once. Private LLM's listing describes use without an internet connection. Reins can also run models on the device, or use your own server."),
        ("Is there a Llama app for iPhone with no subscription?",
         "Private LLM lists a one-time purchase at $4.99 with no subscription. Pinku's Pro can be bought once or yearly. Locally AI and Reins are listed as free to download; check each payment sheet for plans."),
        ("Do I need a computer to run Llama on an iPhone?",
         "No for Locally AI, Enclave, Private LLM and Pinku, which run models on the phone. Reins connects to a server such as Ollama or LM Studio on a computer you own, and also lists on-device models."),
    ],
    "sources": src("us"),
}

PAGES = [EN]
