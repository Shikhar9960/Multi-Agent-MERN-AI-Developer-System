from config.llm import llm

def debugging_agent(error_message, code_context):

    prompt = f"""
    You are a senior debugging engineer.

    Analyze the following error carefully
    and provide:

    1. Root cause of error
    2. Exact fix
    3. Corrected code
    4. Best practices to avoid this issue

    ERROR:
    {error_message}

    CODE:
    {code_context}

    Return detailed debugging solution.
    """

    response = llm.invoke(prompt)

    return response.content