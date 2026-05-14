# Role dice and add number simple MCP server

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


**Open the claude desktop:**<br>
- Check the connector list 
- If there is any error on the screen then
- Go to settings-> developer
- Edit the config file. (My linux: /home/sagor/.config/Claude/claude_desktop_config.json)
- Add the full path example-> "command": "/home/sagor/.local/bin/uv"