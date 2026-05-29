# from rich import print

# # Agents
# from agents.planner_agent import planner_agent
# from agents.frontend_agent import frontend_agent
# from agents.backend_agent import backend_agent
# from agents.database_agent import database_agent
# from agents.command_agent import command_agent
# from agents.integration_agent import integration_agent
# from agents.devops_agent import devops_agent
# from agents.documentation_agent import documentation_agent
# from agents.testing_agent import testing_agent
# from agents.debugging_agent import debugging_agent  

# # File Writer
# from utils.file_writer import save_file


# # USER INPUT
# user_input = input("Enter your project idea: ")


# # =========================
# # PLANNER AGENT
# # =========================

# print("\n[bold cyan]Planner Agent Working...[/bold cyan]\n")

# plan = planner_agent(user_input)

# save_file(
#     "generated_project/docs",
#     "project_plan.txt",
#     plan
# )

# print(plan)


# # =========================
# # FRONTEND AGENT
# # =========================

# print("\n[bold green]Frontend Agent Working...[/bold green]\n")

# frontend_code = frontend_agent(plan)

# save_file(
#     "generated_project/frontend",
#     "App.jsx",
#     frontend_code
# )

# print("Frontend Code Generated ✅")


# # =========================
# # BACKEND AGENT
# # =========================

# print("\n[bold yellow]Backend Agent Working...[/bold yellow]\n")

# backend_code = backend_agent(plan)

# save_file(
#     "generated_project/backend",
#     "server.js",
#     backend_code
# )

# print("Backend Code Generated ✅")


# # =========================
# # DATABASE AGENT
# # =========================

# print("\n[bold magenta]Database Agent Working...[/bold magenta]\n")

# database_code = database_agent(plan)

# save_file(
#     "generated_project/database",
#     "User.js",
#     database_code
# )

# print("Database Code Generated ✅")


# # =========================
# # COMMAND AGENT
# # =========================

# print("\n[bold blue]Command Agent Working...[/bold blue]\n")

# commands = command_agent(plan)

# save_file(
#     "generated_project/commands",
#     "commands.txt",
#     commands
# )

# print("Commands Generated ✅")


# # =========================
# # INTEGRATION AGENT
# # =========================

# print("\n[bold bright_cyan]Integration Agent Working...[/bold bright_cyan]\n")

# integration = integration_agent(plan)

# save_file(
#     "generated_project/docs",
#     "integration_guide.txt",
#     integration
# )

# print("Integration Guide Generated ✅")


# # =========================
# # DEVOPS AGENT
# # =========================

# print("\n[bold bright_green]DevOps Agent Working...[/bold bright_green]\n")

# deployment = devops_agent(plan)

# save_file(
#     "generated_project/docs",
#     "deployment_guide.txt",
#     deployment
# )

# print("Deployment Guide Generated ✅")


# # =========================
# # DOCUMENTATION AGENT
# # =========================

# print("\n[bold bright_magenta]Documentation Agent Working...[/bold bright_magenta]\n")

# readme = documentation_agent(plan)

# save_file(
#     "generated_project",
#     "README.md",
#     readme
# )

# print("README Generated ✅")


# # =========================
# # TESTING AGENT
# # =========================

# print("\n[bold red]Testing Agent Working...[/bold red]\n")

# all_code = f"""
# FRONTEND:
# {frontend_code}

# BACKEND:
# {backend_code}

# DATABASE:
# {database_code}
# """

# testing_report = testing_agent(all_code)

# save_file(
#     "generated_project/docs",
#     "testing_report.txt",
#     testing_report
# )

# print("Testing Report Generated ✅")


# # =========================
# # FINAL MESSAGE
# # =========================

# print("\n")
# print("[bold green]====================================[/bold green]")
# print("[bold green] MERN AI Project Generated Successfully 🚀 [/bold green]")
# print("[bold green]====================================[/bold green]\n")

# print("Check generated_project folder ✅")













from rich import print

# =========================
# AGENTS IMPORT
# =========================

from agents.planner_agent import planner_agent
from agents.frontend_agent import frontend_agent
from agents.backend_agent import backend_agent
from agents.database_agent import database_agent
from agents.command_agent import command_agent
from agents.integration_agent import integration_agent
from agents.devops_agent import devops_agent
from agents.documentation_agent import documentation_agent
from agents.testing_agent import testing_agent
from agents.debugging_agent import debugging_agent

# =========================
# FILE WRITER
# =========================

from utils.file_writer import save_file


# =========================
# USER INPUT
# =========================

user_input = input("Enter your project idea: ")


# =========================
# PLANNER AGENT
# =========================

print("\n[bold cyan]Planner Agent Working...[/bold cyan]\n")

try:

    plan = planner_agent(user_input)

    save_file(
        "generated_project/docs",
        "project_plan.txt",
        plan
    )

    print(plan)

except Exception as e:

    debug_report = debugging_agent(
        str(e),
        "Planner Agent Error"
    )

    save_file(
        "generated_project/docs",
        "planner_debug_report.txt",
        debug_report
    )

    print(debug_report)



# =========================
# FRONTEND AGENT
# =========================

print("\n[bold green]Frontend Agent Working...[/bold green]\n")

try:

    frontend_code = frontend_agent(plan)

    save_file(
        "generated_project/frontend",
        "App.jsx",
        frontend_code
    )

    print("Frontend Code Generated ✅")

except Exception as e:

    debug_report = debugging_agent(
        str(e),
        "Frontend Agent Error"
    )

    save_file(
        "generated_project/docs",
        "frontend_debug_report.txt",
        debug_report
    )

    print(debug_report)



# =========================
# BACKEND AGENT
# =========================

print("\n[bold yellow]Backend Agent Working...[/bold yellow]\n")

try:

    backend_code = backend_agent(plan)

    save_file(
        "generated_project/backend",
        "server.js",
        backend_code
    )

    print("Backend Code Generated ✅")

except Exception as e:

    debug_report = debugging_agent(
        str(e),
        "Backend Agent Error"
    )

    save_file(
        "generated_project/docs",
        "backend_debug_report.txt",
        debug_report
    )

    print(debug_report)



# =========================
# DATABASE AGENT
# =========================

print("\n[bold magenta]Database Agent Working...[/bold magenta]\n")

try:

    database_code = database_agent(plan)

    save_file(
        "generated_project/database",
        "User.js",
        database_code
    )

    print("Database Code Generated ✅")

except Exception as e:

    debug_report = debugging_agent(
        str(e),
        "Database Agent Error"
    )

    save_file(
        "generated_project/docs",
        "database_debug_report.txt",
        debug_report
    )

    print(debug_report)



# =========================
# COMMAND AGENT
# =========================

print("\n[bold blue]Command Agent Working...[/bold blue]\n")

try:

    commands = command_agent(plan)

    save_file(
        "generated_project/commands",
        "commands.txt",
        commands
    )

    print("Commands Generated ✅")

except Exception as e:

    debug_report = debugging_agent(
        str(e),
        "Command Agent Error"
    )

    save_file(
        "generated_project/docs",
        "command_debug_report.txt",
        debug_report
    )

    print(debug_report)



# =========================
# INTEGRATION AGENT
# =========================

print("\n[bold bright_cyan]Integration Agent Working...[/bold bright_cyan]\n")

try:

    integration = integration_agent(plan)

    save_file(
        "generated_project/docs",
        "integration_guide.txt",
        integration
    )

    print("Integration Guide Generated ✅")

except Exception as e:

    debug_report = debugging_agent(
        str(e),
        "Integration Agent Error"
    )

    save_file(
        "generated_project/docs",
        "integration_debug_report.txt",
        debug_report
    )

    print(debug_report)



# =========================
# DEVOPS AGENT
# =========================

print("\n[bold bright_green]DevOps Agent Working...[/bold bright_green]\n")

try:

    deployment = devops_agent(plan)

    save_file(
        "generated_project/docs",
        "deployment_guide.txt",
        deployment
    )

    print("Deployment Guide Generated ✅")

except Exception as e:

    debug_report = debugging_agent(
        str(e),
        "DevOps Agent Error"
    )

    save_file(
        "generated_project/docs",
        "devops_debug_report.txt",
        debug_report
    )

    print(debug_report)



# =========================
# DOCUMENTATION AGENT
# =========================

print("\n[bold bright_magenta]Documentation Agent Working...[/bold bright_magenta]\n")

try:

    readme = documentation_agent(plan)

    save_file(
        "generated_project",
        "README.md",
        readme
    )

    print("README Generated ✅")

except Exception as e:

    debug_report = debugging_agent(
        str(e),
        "Documentation Agent Error"
    )

    save_file(
        "generated_project/docs",
        "documentation_debug_report.txt",
        debug_report
    )

    print(debug_report)



# =========================
# TESTING AGENT
# =========================

print("\n[bold red]Testing Agent Working...[/bold red]\n")

try:

    all_code = f"""
FRONTEND:
{frontend_code}

BACKEND:
{backend_code}

DATABASE:
{database_code}
"""

    testing_report = testing_agent(all_code)

    save_file(
        "generated_project/docs",
        "testing_report.txt",
        testing_report
    )

    print("Testing Report Generated ✅")

except Exception as e:

    debug_report = debugging_agent(
        str(e),
        "Testing Agent Error"
    )

    save_file(
        "generated_project/docs",
        "testing_debug_report.txt",
        debug_report
    )

    print(debug_report)



# =========================
# FINAL MESSAGE
# =========================

print("\n")
print("[bold green]====================================[/bold green]")
print("[bold green] MERN AI Project Generated Successfully 🚀 [/bold green]")
print("[bold green]====================================[/bold green]\n")

print("Check generated_project folder ✅")