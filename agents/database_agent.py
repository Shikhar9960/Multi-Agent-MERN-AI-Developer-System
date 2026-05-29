from config.llm import llm

def database_agent(project_details):

    prompt = f"""
    Create MongoDB mongoose User model.

    Project:
    {project_details}

    Return only pure code.
    """

    response = llm.invoke(prompt)

    return response.content