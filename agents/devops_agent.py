from config.llm import llm

def devops_agent(project_details):

    prompt = f"""
    Give deployment guide for this MERN app.

    Include:
    - Vercel frontend deployment
    - Render backend deployment
    - Environment variables
    - Production setup

    Project:
    {project_details}
    """

    response = llm.invoke(prompt)

    return response.content