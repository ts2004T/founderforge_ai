from services.llm_client import generate_structured_output


async def run_marketing_agent(startup_idea: str, industry: str, target_audience: str, business_goal: str) -> dict:
    fallback = {
        "launch_strategy": "Run a waitlist-led launch with founder narrative and weekly build logs.",
        "channels": ["LinkedIn", "X/Twitter", "Product Hunt", "Founder communities"],
        "growth_loops": ["Template sharing", "Invite-a-founder referrals", "Case study publishing"],
        "content_pillars": ["Startup teardown", "MVP playbooks", "Brand strategy examples"],
    }
    system = "You are a growth strategist. Return strict JSON with keys: launch_strategy, channels, growth_loops, content_pillars."
    user = f"Idea: {startup_idea}\nIndustry: {industry}\nAudience: {target_audience}\nGoal: {business_goal}"
    return await generate_structured_output(system, user, fallback)
