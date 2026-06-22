# OpenClaw From Scratch

A personal AI assistant framework built from scratch, featuring a multi-channel gateway architecture with tool integration, persistent memory, and automated task scheduling.

## Features

- **Multi-Channel Support**: Telegram integration with extensible adapter pattern
- **Tool System**: File operations, shell execution, and cron job management
- **Persistent Memory**: Session management with conversation history
- **Heartbeat Monitoring**: Configurable automated check-ins
- **Cron Scheduling**: Schedule recurring tasks directly through the assistant
- **Dual Interface**: CLI for local interaction, gateway for remote access

## Architecture

```
openclaw_from_scratch/
├── agent/           # Core agent logic, context, and memory
├── channels/        # Communication adapters (Telegram, etc.)
├── config/          # Configuration schema and loading
├── cron/            # Cron service for scheduled tasks
├── session/         # Session management and history
├── tools/           # Available tools (filesystem, exec, cron)
├── workspace-templates/  # Templates for agent workspace
├── gateway.py       # Multi-channel gateway entry point
└── main.py          # CLI entry point
```

## Getting Started

### Prerequisites

- Python 3.9+
- Telegram Bot Token (for gateway mode)

### Installation

1. Clone the repository:
```bash
git clone <your-repo-url>
cd openclaw_from_scratch
```

2. Create a virtual environment:
```bash
python -m venv .venv
```

3. Activate the virtual environment:
   - Windows: `.venv\Scripts\activate`
   - Unix/Mac: `source .venv/bin/activate`

4. Install dependencies:
```bash
pip install -r requirements.txt
```

5. Create a `.env` file with your configuration:
```env
OPENAI_API_KEY=your_openai_key_here
TELEGRAM_BOT_TOKEN=your_telegram_bot_token_here
```

### Usage

#### CLI Mode (Local Console)

Run the assistant in interactive mode:
```bash
python main.py
```

Or single-shot mode:
```bash
python main.py "What files are in my workspace?"
```

#### Gateway Mode (Telegram)

Run the multi-channel gateway:
```bash
python gateway.py
```

This starts:
- Telegram bot listener
- Heartbeat monitoring (if enabled)
- Cron service for scheduled tasks

## Configuration

Configuration is loaded from `~/.ai-assistant/config.json`. Key settings:

- **Telegram**: Bot token, allowed users
- **Heartbeat**: Enable/disable, interval, active hours
- **Workspace**: Default path for agent operations

## Tools Available

The assistant has access to:

- **read_file**: Read file contents
- **write_file**: Create or update files
- **exec**: Execute shell commands
- **cron_add**: Schedule recurring tasks
- **cron_list**: View scheduled tasks
- **cron_remove**: Remove scheduled tasks

## Workspace

The assistant operates in `~/.ai-assistant/workspace` by default, containing:

- `MEMORY.md`: Persistent memory across sessions
- `USER.md`: User profile and preferences
- `SOUL.md`: Assistant personality definition
- `HEARTBEAT.md`: Automated monitoring instructions

## Development

### Project Structure

- **Agent**: Core AI loop, prompt building, and memory management
- **Channels**: Adapters for different communication platforms
- **Tools**: Extensible tool system for agent capabilities
- **Session**: Conversation history persistence
- **Cron**: Scheduled task execution

### Adding New Tools

Create a new tool in `tools/` following the existing pattern:

```python
class MyTool:
    def get_definition(self):
        return {
            "name": "my_tool",
            "description": "What the tool does",
            "parameters": {...}
        }
    
    async def execute(self, **kwargs):
        # Tool implementation
        pass
```

Register the tool in `gateway.py` and/or `main.py`.

## License

[Your License Here]

## Acknowledgments

Built from scratch as a learning project to understand AI assistant architecture.
