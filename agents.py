from ddgs import DDGS
from llm import call_ollama


def research_agent(query):
    results = []

    try:
        with DDGS() as ddgs:
            for r in ddgs.text(query, max_results=3):
                results.append(f"{r['title']}: {r['body']}")
    except Exception as e:
        return f"Search failed: {str(e)}"

    if not results:
        return "No search results found."

    raw_data = "\n".join(results)

    system_prompt = """
    You are a Research Agent.

    - Extract key facts from the given web data
    - Use bullet points
    - Keep it concise and factual
    - Do not explain deeply
    """

    return call_ollama(system_prompt, raw_data)


def analyst_agent(research_data):

    system_prompt = """
    You are an Analyst Agent.

    - Analyze the research data
    - Explain step-by-step
    - Identify key insights and relationships
    - Keep it structured and clear
    """

    return call_ollama(system_prompt, research_data)


def response_agent(query, analysis):

    user_content = f"""
    User Question:
    {query}

    Analysis:
    {analysis}
    """

    system_prompt = """
    You are a Response Agent.

    Provide a detailed and well-structured answer:

    - Start with a clear overview
    - Explain key points in paragraphs
    - Add context and examples if relevant
    - Make it easy to understand
    - End with a short summary
    """

    return call_ollama(system_prompt, user_content)


def multi_agent_pipeline(query):

    print("Step 1: Research Agent")
    research = research_agent(query)

    print("Step 2: Analyst Agent")
    analysis = analyst_agent(research)

    print("Step 3: Response Agent")
    final = response_agent(query, analysis)

    print("Done")

    return {"research": research, "analysis": analysis, "final": final}
