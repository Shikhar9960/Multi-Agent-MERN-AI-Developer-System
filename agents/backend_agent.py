from config.llm import llm

def backend_agent(project_details):

    prompt = f"""
    Create Express server.js code only.

    Project:
    {project_details}

    Return only pure code.
    """

    response = llm.invoke(prompt)

    return response.content