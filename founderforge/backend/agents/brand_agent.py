from services.llm_client import generate_structured_output


async def run_brand_agent(startup_idea: str, industry: str, target_audience: str, business_goal: str) -> dict:
    fallback = {
        "startup_name": "FounderForge AI",
        "tagline": "From Idea to Identity.",
        "target_audience": target_audience,
        "visual_identity": "Dark futuristic palette with neon cyan and violet accents.",
        "brand_personality": ["Confident", "Strategic", "Builder-first", "Premium"],
    }
    system = "You are a brand strategist. Return strict JSON with keys: startup_name, tagline, target_audience, visual_identity, brand_personality."
    user = f"Idea: {startup_idea}\nIndustry: {industry}\nAudience: {target_audience}\nGoal: {business_goal}"
    return await generate_structured_output(system, user, fallback)
