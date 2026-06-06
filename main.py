import asyncio
import os
import sys
from datetime import datetime, timezone

from agent.loop import console, run_agent
from session.manager import SessionManager
from tools.exec import ExecTool
from tools.filesystem import ReadFileTool, WriteFileTool

WORKSPACE = os.path.expanduser("~/.ai-assistant/workspace")


def build_system_prompt() -> str:
    now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    cwd = os.getcwd()
    return (
        f"You are a personal AI assistant.\n"
        f"Current date/time: {now}\n"
        f"Current working dir: {cwd}\n"
        f"Workspace: {WORKSPACE}\n"
        f"When writing files, always use absolute paths unless the user explicitly specifies otherwise.\n"
        f"Store any files you create in the workspace {WORKSPACE} unless the user specifies a different locations.\n"
        f"When tasks are successful, just say 'Done'. Only give extra information when there are any errors.\n"
    )

async def main():
    session = SessionManager("cli:default")
    history = session.load()
    tools = [ReadFileTool(), WriteFileTool(), ExecTool()]
    system_prompt = build_system_prompt()

    # Single-shot mode
    if len(sys.argv) > 1:
        user_message = " ".join(sys.argv[1:])
        text, new_messages = await run_agent(
            user_message, tools, history=history, system_prompt=system_prompt
        )
        session.append(new_messages)
        return

    # Interactive mode
    console.print("[bold]AI Assistant[/bold] - type [dim]exit[/dim] or [dim]quit[/dim] to stop\n")
    while True:
        try:
            console.print("[bold cyan]you[/bold cyan]", end=" ")
            user_input = input().strip()
        except (EOFError, KeyboardInterrupt):
            console.print("\n[dim]Goodbye.[/dim]")
            break

        if not user_input:
            continue
        if user_input.lower() in ("exit", "quit"):
            console.print("[dim]Goodbye.[/dim]")
            break

        _, new_messages = await run_agent(
            user_input, tools, history=history, system_prompt=system_prompt
        )
        session.append(new_messages)
        history.extend(new_messages)
        console.print()


if __name__ == "__main__":
    asyncio.run(main())