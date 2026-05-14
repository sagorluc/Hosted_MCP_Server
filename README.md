# Role dice and add number simple MCP server

### Overview
- [Setup rules](#setup-rules)
- [Deploy MCP Server](#deploy-mcp-server)
- [Claude Desktop Remote server](#claude-desktop-remote-mcp-server)
- [Claude Desktop Local server](#claude-desktop-local-mcp-server)
- [Claude Desktop Proxy server](#claude-desktop-proxy-server)

### Setup rules
![Basic setup rules](images/01setup_build_remote_server.png)

**Install UV:**<br>
- `install uv` if don't have on mechine

**Initialize the project:**<br>
```bash
uv init                     # initialize the project
pip install fastmcp         # install the fastmcp 
source .venv/bin/activate   # active the virtual env
```



**After build the server:**<br>
Test the server with MCP inspector: 
```bash
uv run fastmcp dev inspector main.py

or 

DANGEROUSLY_OMIT_AUTH=true uv run fastmcp dev inspector main.py # Disable proxy auth (if you see connection errors)
```

Run the server: 
```bash
# Server must be running. otherwise can't connect on inspector dashboard
uv run main.py 

or 

fastmcp run main.py --transport http --host 0.0.0.0 --port 8000
```

Add the server to claude-desktop(client): 
```bash
uv run fastmcp install claude-desktop main.py
```
**Test the conncetion by inspector:**<br>
![Inspector deshboard](images/02mcp_inspector_remote_server.png)

---

## Deploy MCP Server
- Go to: [FastMCP Cloud](https://fastmcp.cloud)
- Create an account if you don’t have one
- Connect your GitHub account
- Select the GitHub repository you want to deploy

Then configure:
- Server Name
- Entrypoint → path to your main.py
    - Example:
    ```file
        main.py
    ```
- Select branch (if needed)
- Click Deploy

**Important Requirements Before Deployment:**<br>
Your project should contain:
```
main.py
pyproject.toml
requirements.txt (optional)
```
And your MCP server should expose:
```python
mcp = FastMCP("MyServer")
```
with:
```
if __name__ == "__main__":
    mcp.run()
```
**After Deployment:**<br>
FastMCP Cloud will generate a public MCP endpoint like:
```url
https://simple-mcp.fastmcp.app/mcp
```
Copy this URL.

---

### Claude Desktop (Remote MCP Server)
1️⃣ Open Claude Desktop
- Go to:
    ```
    Settings → Connectors
    ```
- Click:
    ```
    Manage Connectors
    ```
- Click:
    ```
    + Add Custom Connector
    ```

2️⃣ Add Remote MCP URL
Paste deployed MCP endpoint:
```
https://simple-mcp.fastmcp.app/mcp
```
Then click Connect.

**Important Remote MCP Notes:**<br>
Your deployed server must:
- be publicly accessible
- support streamable-http
- expose /mcp endpoint
Example:
```python
mcp.run(
    transport="streamable-http"
)
```
**Recommended Production Setup:**<br>
For remote deployment:
```python
mcp.run(
    transport="streamable-http",
    host="0.0.0.0",
    port=8000
)
```

---

### Claude Desktop (Local MCP Server)
1️⃣ Open Claude Desktop
- Go to:
    ```
    Settings → Developer
    ```
- Open:
    ```
    Edit Config
    ```

Linux config path:
```
~/.config/Claude/claude_desktop_config.json
```
Example:
```json
{
  "mcpServers": {
    "my-server": {
      "command": "/home/sagor/.local/bin/uv",
      "args": [
        "run",
        "python",
        "/home/sagor/project/main.py"
      ]
    }
  }
}
```
**Important Local MCP Notes:**<br>
- Use full absolute path for:
    - uv
    - python
    - main.py

Check uv path:
```bash
which uv
```
**Restart Claude Desktop:**<br>
After editing config:
```bash
# in my case
cd Desktop

pkill claude
```
Then reopen Claude Desktop.

---

**Local vs Remote MCP:**<br>
| Type       | Usage                          |
| ---------- | ------------------------------ |
| Local MCP  | runs on your machine via stdio |
| Remote MCP | hosted on cloud via HTTP       |

**Common Problems:**<br>
| Problem               | Fix                   |
| --------------------- | --------------------- |
| Connector not showing | Restart Claude        |
| command not found     | Use full path         |
| connection refused    | Server not running    |
| `/sse` error          | Use `/mcp` endpoint   |
| proxy error           | Use Direct connection |

---

## Claude Desktop Proxy Server
Claude desktop is resticted to `Add Custom Connector` without pro plan.

This is the solution to test remote server.

![Proxy server flowchat](images/03mcp_proxy_server.png)

Example:
```python
from fastmcp import FastMCP

mcp = FastMCP.as_proxy("https://simple-mcp.fastmcp.app/mcp", name="Simple MCP Proxy")

if __name__ == "__main__":
    # This runs via STDIO, which Claude Desktop can connect to as a local server.
    mcp.run() 
```
**After build the server:**<br>
Test the server with MCP inspector: 
```bash
uv run fastmcp dev inspector proxy_server.py
```

Run the server: 
```bash
# Server must be running. otherwise can't connect on inspector dashboard
uv run proxy_server.py 
```

Add the server to claude-desktop(client): 
```bash
uv run fastmcp install claude-desktop proxy_server.py
```

Linux config path:
```
~/.config/Claude/claude_desktop_config.json
```
Example:
```json
{
  "mcpServers": {
    "my-server": {
      "command": "/home/sagor/.local/bin/uv",
      "args": [
        "run",
        "python",
        "/home/sagor/project/main.py"
      ]
    }
  }
}
```