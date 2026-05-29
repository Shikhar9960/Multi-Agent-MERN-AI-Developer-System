
from config.llm import llm

def frontend_agent(project_details):

    prompt = f"""
    Create React App.jsx code only.

    Project:
    {project_details}

    Return only pure code.
    """

    response = llm.invoke(prompt)

    return response.content