"""Code generator for RPC interface."""

import json
from pathlib import Path
from typing import Dict, Any, List


class CodeGenerator:
    """Generate Python code from interface definition."""

    def __init__(self, interface_file: str):
        """Initialize generator with interface file."""
        with open(interface_file) as f:
            self.interface = json.load(f)

    def generate_client(self, output_file: str) -> None:
        """Generate client code from interface."""
        service_name = self.interface["service"]
        methods = self.interface["methods"]

        code = self._client_header(service_name)
        for method in methods:
            code += self._generate_client_method(method)

        with open(output_file, "w") as f:
            f.write(code)

    def generate_server_handler(self, output_file: str) -> None:
        """Generate server handler stubs."""
        service_name = self.interface["service"]
        methods = self.interface["methods"]

        code = self._server_header(service_name)
        for method in methods:
            code += self._generate_handler_stub(method)

        with open(output_file, "w") as f:
            f.write(code)

    def generate_docs(self, output_file: str) -> None:
        """Generate API documentation."""
        service_name = self.interface["service"]
        version = self.interface.get("version", "1.0")
        methods = self.interface["methods"]

        doc = f"# {service_name} API v{version}\n\n"
        for method in methods:
            doc += self._method_docs(method)

        with open(output_file, "w") as f:
            f.write(doc)

    def _client_header(self, service_name: str) -> str:
        return (
            '"""Auto-generated client code."""\n'
            "from rpc_framework import RPCClient\n\n"
            f"class {service_name}Client:\n"
            '    """Auto-generated client."""\n'
            "    def __init__(self, host='localhost', port=5000):\n"
            "        self.rpc = RPCClient(host, port)\n\n"
        )

    def _server_header(self, service_name: str) -> str:
        return (
            '"""Auto-generated server handler stubs."""\n'
            f"class {service_name}:\n"
            '    """Service implementation."""\n\n'
        )

    def _generate_client_method(self, method: Dict[str, Any]) -> str:
        name = method["name"]
        params = method.get("params", [])
        param_names = ", ".join(p["name"] for p in params)
        param_call = ", ".join(f'{p["name"]}={p["name"]}' for p in params)

        code = f"    def {name}(self"
        if params:
            code += f", {param_names}"
        code += "):\n"
        code += f'        """{method.get("description", "")}"""\n'
        code += f'        return self.rpc.call("{name}"'
        if param_call:
            code += f", {param_call}"
        code += ")\n\n"
        return code

    def _generate_handler_stub(self, method: Dict[str, Any]) -> str:
        name = method["name"]
        params = method.get("params", [])
        param_names = ", ".join(p["name"] for p in params)

        code = f"    def {name}(self"
        if params:
            code += f", {param_names}"
        code += "):\n"
        code += f'        """{method.get("description", "")}"""\n'
        code += "        raise NotImplementedError()\n\n"
        return code

    def _method_docs(self, method: Dict[str, Any]) -> str:
        name = method["name"]
        desc = method.get("description", "")
        params = method.get("params", [])
        ret = method.get("returns", {})

        doc = f"## {name}\n{desc}\n\n"
        if params:
            doc += "### Parameters\n"
            for param in params:
                doc += f"- **{param['name']}** ({param['type']}): {param.get('description', '')}\n"
            doc += "\n"
        if ret:
            doc += "### Returns\n"
            if ret.get("type") == "object":
                for field, ftype in ret.get("fields", {}).items():
                    doc += f"- **{field}** ({ftype})\n"
            else:
                doc += f"- ({ret.get('type', 'unknown')})\n"
            doc += "\n"
        return doc
