from services.llm_client import generate_structured_output


async def run_validation_agent(startup_idea: str, industry: str, target_audience: str, business_goal: str) -> dict:
    fallback = {
        "problem_solution_fit": "The idea addresses a visible pain point and has a clear problem framing.",
        "market_potential": "Large TAM with niche wedge opportunity for early traction.",
        "competitors": ["Incumbent A", "Emerging SaaS B", "Manual alternatives"],
        "risks": ["Acquisition costs", "Feature parity pressure", "Retention risk"],
        "usp": "Integrated AI agent swarm combining validation, build, brand, and launch in one flow.",
    }
    system = "You are a startup validation analyst. Return strict JSON with keys: problem_solution_fit, market_potential, competitors, risks, usp."
    user = f"Idea: {startup_idea}\nIndustry: {industry}\nAudience: {target_audience}\nGoal: {business_goal}"
    return await generate_structured_output(system, user, fallback)
