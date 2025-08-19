from agents import Agent, Runner

class WeatherAgent(Agent):
    def handle(self, query, context):
        city = context.get("city", "Unknown")
        return f"🌤️ The weather in {city} is expected to be sunny."

class ShoppingAgent(Agent):
    def handle(self, query, context):
        budget = context.get("budget", 100)
        return f"🛒 Showing headphones under ${budget}: JBL, Sony, Soundcore."

class OrchestratorAgent:
    def __init__(self):
        self.weather = WeatherAgent()
        self.shopping = ShoppingAgent()

    def run(self, query, context):
        if "weather" in query.lower():
            return self.weather.handle(query, context)
        elif "buy" in query.lower() or "headphones" in query.lower():
            return self.shopping.handle(query, context)
        else:
            return "❓ I’m not sure how to handle that."

# --- Example run with local context ---
if __name__ == "__main__":
    orchestrator = OrchestratorAgent()

    # Local context: city + budget
    local_context = {"city": "Dubai", "budget": 80}

    queries = [
        "What's the weather today?",
        "I want to buy headphones"
    ]

    for q in queries:
        print(f"\n🔹 User: {q}")
        print(f"🤖 Agent: {orchestrator.run(q, local_context)}")
