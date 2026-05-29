from config.llm import llm

def command_agent(project_details):

    prompt = f"""
    Give all terminal commands required
    to run this MERN project.

    Include:
    - frontend setup
    - backend setup
    - npm installs
    - run commands
    - mongodb connection
    - environment setup

    Project:
    {project_details}

    Return properly formatted commands.
    """

    response = llm.invoke(prompt)

    return response.content