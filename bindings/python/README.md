# namumark

CPython 3.9+ binding for namumark. Source builds require Python headers and a C11 compiler.

```python
import json
import namumark

print(namumark.render_html("== Title ==\n"))
tree = json.loads(namumark.render_ast_json("content"))
```
