from services.llm_client import generate_structured_output


async def run_product_agent(startup_idea: str, industry: str, target_audience: str, business_goal: str) -> dict:
    fallback = {
        "mvp_features": ["Idea intake", "Agent pipeline", "Dashboard tabs", "Export summary"],
        "roadmap": ["Week 1: Core workflow", "Week 2: Polish UI + feedback", "Week 3: Launch beta"],
        "monetization": "Freemium with paid premium blueprint exports and team collaboration.",
        "stack": "React + Tailwind frontend, FastAPI backend, MongoDB, OpenAI-compatible LLM.",
    }
    system = "You are a product architect. Return strict JSON with keys: mvp_features, roadmap, monetization, stack."
    user = f"Idea: {startup_idea}\nIndustry: {industry}\nAudience: {target_audience}\nGoal: {business_goal}"
    return await generate_structured_output(system, user, fallback)
