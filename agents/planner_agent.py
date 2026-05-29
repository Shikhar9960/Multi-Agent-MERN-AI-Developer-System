from config.llm import llm

def planner_agent(user_input):

    prompt = f"""
    You are a senior MERN architect.

    Create complete architecture for:
    {user_input}

    Divide into:
    - frontend
    - backend
    - database
    - authentication
    - deployment
    """

    response = llm.invoke(prompt)

    return response.content