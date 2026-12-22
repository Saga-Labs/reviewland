"""Best apps to run Qwen on iPhone. EN. Pinku (ours, Saga Ltd.) is the last entry: the list is ordered by
number of ratings and it has only 13.

Search term: "qwen" (App Store search hints, US, 22 Dec 2026: "qwen 3.5", "qwen alibaba", "qwen image", "qwen2.5").
Checked 2026-12-22 (UTC): iTunes lookup (US) for the six apps (name, seller, price, rating, version, date,
minimum iOS and description). What each app does comes only from each listing's own text.
"""

DAY = "2026-12-22"


def src(cc="us"):
    return [
        ("Locally AI by LM Studio (App Store)", f"https://apps.apple.com/{cc}/app/id6741426692"),
        ("Enclave - Local AI Assistant (App Store)", f"https://apps.apple.com/{cc}/app/id6476614556"),
        ("Private LLM - Local AI Chat (App Store)", f"https://apps.apple.com/{cc}/app/id6448106860"),
        ("Reins: for Ollama & LM Studio (App Store)", f"https://apps.apple.com/{cc}/app/id6739738501"),
        ("LM Station-Run AI Offline (App Store)", f"https://apps.apple.com/{cc}/app/id6753220281"),
        ("Pinku: Local AI Chat Private LLM (App Store)", f"https://apps.apple.com/{cc}/app/id6754878073"),
    ]


EN = {
    "group": "qwen-apps", "lang": "en", "store": "us", "cover": None,
    "path": "best-apps-run-qwen-iphone/",
    "ct": "rl-qwen-apps",
    "category": "AI",
    "published": DAY, "updated": DAY, "checked": DAY,
    "title": "Best Apps to Run Qwen on iPhone (2026)",
    "h1": "Best apps to run Qwen on iPhone (2026)",
    "description": "Six iPhone apps whose listings say they run Alibaba's Qwen models: which Qwen versions each names, whether they run offline or through a server, price, rating and version. Checked on the App Store on 22 December 2026.",
    "llms": "Compares six iPhone apps that list Alibaba Qwen models (Locally AI, Enclave, Private LLM, Reins, LM Station and Pinku) by the Qwen versions each listing names, offline or server use, price, rating and version. Checked on the US App Store on 22 December 2026.",
    "answer": [
        "Locally AI by LM Studio (4.7, about 2,200 ratings) and Enclave (4.7, about 1,150) are the best-rated iPhone apps whose listings name Alibaba's Qwen among the models they run offline. Private LLM is a one-time $4.99 purchase that names Qwen 3 and Qwen 2.5, and Reins runs Qwen through your own Ollama or LM Studio server or on the device.",
        "If you want a specific Qwen size on the phone, Pinku lists Qwen3 0.6B, 1.7B, 4B and 8B plus Qwen3.5 2B with their download sizes, and LM Station names the Qwen3 series with vision and image models. Every figure below is from each app's own US App Store listing on 22 December 2026.",
    ],
    "columns": ["App", "Qwen models the listing names", "Price (US)", "Rating (US)", "Best for"],
    "table_note": "Price and rating are from the US App Store as of Dec 22, 2026. \"Free\" means free to download; plan prices are shown only where the listing text states them. The Qwen models each app offers come from each app's own description. Ratings are rounded to one decimal.",
    "apps": [
        {
            "name": "Locally AI by LM Studio", "id": 6741426692, "anchor": "locally-ai",
            "developer": "Element Labs Inc",
            "row": ["Qwen 3, next to Llama 3.2, Gemma 2 and 3 and DeepSeek", "Free; plan prices not in the listing", "4.7 (2,185 ratings)", "A simple offline chat with the most ratings"],
            "best_for": "a plain offline chat app with the largest number of ratings.",
            "facts": [
                "The listing says you can run models like Llama, Gemma, Qwen and more on iPhone and iPad, offline, with no login and no data collection, powered by Apple MLX.",
                "It names Qwen 3 in its model list, next to Llama 3.2, Google Gemma 2 and 3 and DeepSeek.",
                "Version 1.67.0 (4 Nov 2026), iOS 18.1 or later, rated 12+.",
            ],
            "limits": "the listing names Qwen 3 only, with no sizes, and does not state plan prices.",
        },
        {
            "name": "Enclave - Local AI Assistant", "id": 6476614556, "anchor": "enclave",
            "developer": "Piotr Gorzelany",
            "row": ["Qwen by Alibaba among hundreds of open models, no version named", "Free; Pro subscription, price not in the listing", "4.7 (1,150 ratings)", "Local models plus optional cloud models and voice chat"],
            "best_for": "mixing offline models with optional cloud models in one app.",
            "facts": [
                "The listing says it runs entirely on your iPhone with no account, no cloud and no data collection, and lists \"Qwen by Alibaba\" among the model families you can download.",
                "It says Pro adds cloud models from Anthropic, OpenAI, Google, xAI and others, and it lists on-device voice chat and attaching PDFs, text files, images and source code.",
                "Version 1.79.0 (24 Nov 2026), iOS 27.0 or later, rated 17+.",
            ],
            "limits": "the listing names Qwen without a version, needs iOS 27.0 and is rated 17+.",
        },
        {
            "name": "Private LLM - Local AI Chat", "id": 6448106860, "anchor": "private-llm",
            "developer": "Numen Technologies Limited",
            "row": ["Qwen 3 (Qwen3-4B-Instruct-2507), Qwen 2.5 (0.5B to 7B) and Qwen 2.5 Coder (0.5B to 14B)", "$4.99 one-time purchase", "4.1 (769 ratings)", "A one-time purchase with no subscription and the longest Qwen list"],
            "best_for": "paying once and choosing among several Qwen sizes, including Coder models.",
            "facts": [
                "The listing says it is available for a one-time purchase with no subscription, with Family Sharing, and runs open-source models with OmniQuant quantization.",
                "It names Qwen 3 based models (Qwen3-4B-Instruct-2507), Qwen 2.5 based models (0.5B, 1.5B, 3B and 7B) and Qwen 2.5 Coder based models (0.5B, 1.5B, 3B, 7B and 14B).",
                "Version 1.9.20 (16 Dec 2026), iOS 17.0 or later, rated 12+.",
            ],
            "limits": "it is the only paid-up-front app here, and at 4.1 it has the lowest rating of the four larger apps.",
        },
        {
            "name": "Reins: for Ollama & LM Studio", "id": 6739738501, "anchor": "reins",
            "developer": "Ibrahim Cetin",
            "row": ["Qwen among Gemma, Llama and others, through your server or on the device", "Free; plan prices not in the listing", "4.6 (365 ratings)", "A chat front end for your own Ollama or LM Studio server"],
            "best_for": "running larger Qwen models on a computer you own and chatting from the phone.",
            "facts": [
                "The listing says it connects to your Ollama, LM Studio or any OpenAI-compatible server and also runs models on the device with no server required.",
                "It names Gemma, Qwen, Llama and more, and lists tools, web search, per-chat system prompts and settings such as temperature and context size.",
                "Version 2.4.1 (19 Dec 2026), iOS 17.0 or later, rated 4+.",
            ],
            "limits": "the listing names Qwen without a version, and the server route needs a computer running Ollama or LM Studio.",
        },
        {
            "name": "LM Station-Run AI Offline", "id": 6753220281, "anchor": "lm-station",
            "developer": "启行 冉",
            "row": ["The Qwen3 series and DeepSeek-Qwen, next to Gemma 3 and 4 and Llama 3.2", "Free; plan prices not in the listing", "4.4 (36 ratings)", "Offline models plus vision, image generation and cloud providers"],
            "best_for": "a workbench that mixes offline Qwen with image models and custom cloud endpoints.",
            "facts": [
                "The listing says local models run offline for text generation, vision-language understanding and image generation, and names the Qwen3 series, DeepSeek-Qwen, Gemma 3 and 4, Llama 3.2, LFM2.5-VL, Z-Image Turbo and SDXL Turbo.",
                "It also lists custom AI providers and API endpoints, web search, a Canvas for documents and a Deep Research mode.",
                "Version 4.6 (18 Dec 2026), iOS 18.0 or later, rated 12+.",
            ],
            "limits": "it has only 36 ratings, and its listing mixes offline models with cloud providers, so check which mode a chat uses.",
        },
        {
            "name": "Pinku: Local AI Chat Private LLM", "id": 6754878073, "anchor": "pinku", "ours": True,
            "developer": "Saga Ltd.",
            "row": ["Qwen3 0.6B, 1.7B, 4B and 8B, and Qwen3.5 2B, among 12 open models", "Free to download; Pro (yearly with a free trial, or a one-time purchase) is required to use the models", "4.7 (13 ratings)", "Qwen3 reasoning models with download sizes shown, on iPhone and Mac"],
            "best_for": "picking a Qwen size to fit your phone's memory, with every chat kept on the device.",
            "facts": [
                "The listing says Pinku runs open-source LLMs on your iPhone and Mac with Apple MLX and works in airplane mode after you download a model once, with no account and no telemetry on your chats.",
                "It lists Qwen3 0.6B (0.4 GB), Qwen3 1.7B (1.0 GB), Qwen3.5 2B (1.7 GB), Qwen3 4B (2.3 GB) and Qwen3 8B (4.7 GB), and says Qwen3 is a reasoning model that thinks step by step before it answers.",
                "It says it only lists the models your device has enough memory to run, and that you can attach a PDF or text file and ask about it.",
                "Pro is described as required to use the AI models: a yearly subscription with a free trial, or a one-time purchase. Version 1.5.11, 34 languages.",
            ],
            "limits": "it has only 13 ratings and a Pro purchase is needed before any model runs.",
        },
    ],
    "who": [
        "<strong>You want a plain offline chat app with the most ratings:</strong> Locally AI.",
        "<strong>You want local models plus optional cloud models and voice chat:</strong> Enclave.",
        "<strong>You want to pay once and have the most Qwen sizes:</strong> Private LLM.",
        "<strong>You already run Ollama or LM Studio on a computer:</strong> Reins.",
        "<strong>You want Qwen next to image models and cloud providers:</strong> LM Station.",
        "<strong>You want to see each Qwen3 size and its download before you pick, on iPhone and Mac:</strong> Pinku.",
    ],
    "cases": [
        "Chatting with an open model on a plane (all apps except the server route of Reins).",
        "Choosing a smaller Qwen model for an older phone (Pinku, Private LLM).",
        "Using a Qwen Coder model for programming questions (Private LLM).",
        "Chatting from the phone with a bigger Qwen model on your own computer (Reins).",
    ],
    "method": [
        "On 22 December 2026 we searched the US App Store for the phrase the App Store suggests for \"qwen\" and for Qwen local apps, kept apps whose own description names Qwen, and looked up six with Apple's lookup data (name, seller, price, rating, version, date, minimum iOS and description).",
        "We did not install or test the apps. What each one does is what its listing says. Apps are ordered by number of ratings, highest first.",
        "Prices are only what a listing's text states. Content and availability change by country and can change after the checked date.",
    ],
    "faq": [
        ("What is Qwen?",
         "Qwen is the name of Alibaba's family of open models. The listings on this page name Qwen 2.5, Qwen 2.5 Coder, Qwen 3, Qwen3 in several sizes and Qwen3.5 2B, and some name Qwen without a version."),
        ("Which iPhone app lists the most Qwen models?",
         "Private LLM names Qwen 3, Qwen 2.5 in four sizes and Qwen 2.5 Coder in five sizes. Pinku lists five Qwen3 and Qwen3.5 models with their download sizes, and LM Station names the Qwen3 series."),
        ("Can I run Qwen on iPhone without internet?",
         "Yes. Locally AI, Enclave, LM Station and Pinku each say they run models on the device offline, and Pinku says it works in airplane mode after you download a model once. Private LLM's listing describes use without an internet connection. Reins can also run models on the device, or use your own server."),
        ("Is there a Qwen app for iPhone with no subscription?",
         "Private LLM lists a one-time purchase at $4.99 with no subscription. Pinku's Pro can be bought once or yearly. Locally AI, Reins and LM Station are listed as free to download; check each payment sheet for plans."),
        ("Do I need a computer to run Qwen on an iPhone?",
         "No for Locally AI, Enclave, Private LLM, LM Station and Pinku, which run models on the phone. Reins connects to a server such as Ollama or LM Studio on a computer you own, and also lists on-device models."),
    ],
    "sources": src("us"),
}

PAGES = [EN]
