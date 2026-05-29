from config.llm import llm

def testing_agent(all_code):

    prompt = f"""
    Review this MERN stack code.

    Find:
    - bugs
    - improvements
    - security issues

    {all_code}
    """

    response = llm.invoke(prompt)

    return response.content