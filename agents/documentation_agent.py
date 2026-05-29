from config.llm import llm

def documentation_agent(project_details):

    prompt = f"""
    Create professional README.md

    Include:
    - project overview
    - installation
    - setup
    - run instructions
    - technologies

    Project:
    {project_details}
    """

    response = llm.invoke(prompt)

    return response.content