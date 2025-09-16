import gradio as gr
import random

response_map = {
    "recipe": [
        "Try using leftovers in new recipes like vegetable soups, stir-fries, or casseroles!",
        "Leftover ingredients can be great for making frittatas, smoothies, or homemade stock.",
        "Bread that's going stale makes excellent breadcrumbs or croutons.",
        "Fruit that's too ripe is perfect for smoothies, jams, or muffins."
    ],
    "leftover": [
        "Leftovers can be transformed into delicious meals like fried rice or pasta salads.",
        "Consider freezing leftovers for later use to reduce waste.",
        "Use leftover potatoes for hash browns or potato pancakes.",
        "Blend leftover roasted vegetables into a hearty soup."
    ],
    "expired": [
        "Remember, 'best before' dates are about quality, not safety. Use your senses to judge food safety.",
        "If food is expired but looks and smells fine, it might still be safe to consume.",
        "When in doubt, trust sight, smell, and taste—but avoid expired meat and seafood."
    ],
    "store": [
        "Store fruits and veggies in the fridge to keep them fresh longer.",
        "Use airtight containers for herbs and greens to preserve freshness.",
        "Keep bananas away from other produce to slow ripening.",
        "Store onions and potatoes separately to avoid quicker spoilage."
    ],
    "compost": [
        "Composting food scraps helps reduce landfill waste and enriches soil.",
        "You can compost vegetable peelings, coffee grounds, and eggshells.",
        "Avoid composting meat or oily foods as they attract pests.",
        "Even tea bags and shredded paper can go in your compost bin."
    ],
    "donate": [
        "Local food banks and charities often accept surplus food donations.",
        "Check guidelines to see what kinds of food you can donate safely.",
        "Community fridges are a great option to donate excess cooked meals.",
        "Non-perishable canned goods are best for long-term donations."
    ],
    "statistics": [
        "Did you know one-third of all food produced globally is wasted each year?",
        "Food waste contributes to 8-10% of global greenhouse gas emissions.",
        "Reducing food waste could save billions of dollars annually worldwide.",
        "Households are responsible for the largest share of food waste in many countries."
    ]
}

def chatbot_response(message, history):
    history = history or []
    user_message = message.lower()

    # Find matching category in message
    for key, responses in response_map.items():
        if key in user_message:
            bot_reply = random.choice(responses)
            history.append({"role": "user", "content": message})
            history.append({"role": "assistant", "content": bot_reply})
            return "", history

    # Default fallback
    fallback = "Sorry, I didn't quite understand that. Please ask about food storage, leftovers, composting, donation, or waste reduction tips."
    history.append({"role": "user", "content": message})
    history.append({"role": "assistant", "content": fallback})
    return "", history

with gr.Blocks() as demo:
    gr.Markdown("## 🥦 Food Waste Helper Bot")
    chatbot = gr.Chatbot(type="messages")  # ✅ use messages format
    msg = gr.Textbox(placeholder="Type your message here...")
    clear = gr.Button("Clear")

    chatbot.value = [
        {"role": "assistant", "content": "👋 Hello! I’m your Food Waste Helper Bot. Ask me about recipes, storage, composting, or donating surplus food."}
    ]

    msg.submit(chatbot_response, [msg, chatbot], [msg, chatbot])
    clear.click(lambda: [], None, chatbot, queue=False)

demo.launch()

