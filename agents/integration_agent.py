from config.llm import llm

def integration_agent(project_details):

    prompt = f"""
    Explain how to connect:

    - React frontend
    - Express backend
    - MongoDB Atlas

    Include:
    - axios connection
    - cors setup
    - API calling
    - mongoose connection

    Project:
    {project_details}
    """

    response = llm.invoke(prompt)

    return response.content