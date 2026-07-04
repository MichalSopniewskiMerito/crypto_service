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

    def generate_serializers(self, output_file: str) -> None:
        """Generate type-specific serializers for all methods."""
        code = self._serializer_header()

        for method in self.interface["methods"]:
            # Generate param serializer
            params = method.get("params", [])
            if params:
                code += self._generate_param_serializer(method["name"], params)

            # Generate return deserializer
            returns = method.get("returns", {})
            if returns:
                code += self._generate_return_deserializer(method["name"], returns)

        with open(output_file, "w") as f:
            f.write(code)

    def _serializer_header(self) -> str:
        return (
            '"""Auto-generated serializers for RPC interface."""\n\n'
            "from rpc_framework.serializer import BinaryProtocol\n\n"
        )

    def _generate_param_serializer(self, method_name: str, params: List[Dict]) -> str:
        """Generate serializer for method parameters."""
        code = f"def serialize_{method_name}_params("
        param_names = ", ".join(p["name"] for p in params)
        code += param_names + ") -> bytes:\n"
        code += f'    """Serialize {method_name} parameters."""\n'
        code += "    serialized = b''\n"

        for param in params:
            pname = param["name"]
            ptype = param["type"]
            code += self._serialize_param(pname, ptype, "    ", "serialized")

        code += "    return serialized\n\n"
        return code

    def _generate_return_deserializer(self, method_name: str, returns: Dict) -> str:
        """Generate deserializer for method return value."""
        code = f"def deserialize_{method_name}_result(data: bytes) -> dict:\n"
        code += f'    """Deserialize {method_name} result."""\n'
        code += "    result = {}\n"
        code += "    offset = 0\n"

        if returns.get("type") == "object":
            for field, ftype in returns.get("fields", {}).items():
                code += self._deserialize_field(field, ftype, "    ")

        code += "    return result\n\n"
        return code

    def _serialize_param(
        self, name: str, ptype: str, indent: str, varname: str = "data"
    ) -> str:
        """Generate serialization code for parameter."""
        if ptype == "int":
            return f"{indent}{varname} += BinaryProtocol.write_int({name})\n"
        elif ptype == "str":
            return f"{indent}{varname} += BinaryProtocol.write_string({name})\n"
        elif ptype == "bytes":
            return f"{indent}{varname} += BinaryProtocol.write_bytes({name})\n"
        elif ptype == "bool":
            return f"{indent}{varname} += BinaryProtocol.write_bool({name})\n"
        else:
            return f"{indent}# TODO: handle type {ptype}\n"

    def _deserialize_field(self, field: str, ftype: str, indent: str) -> str:
        """Generate deserialization code for field."""
        if ftype == "int":
            return f'{indent}result["{field}"], offset = BinaryProtocol.read_int(data, offset)\n'
        elif ftype == "str":
            return f'{indent}result["{field}"], offset = BinaryProtocol.read_string(data, offset)\n'
        elif ftype == "bytes":
            return f'{indent}result["{field}"], offset = BinaryProtocol.read_bytes(data, offset)\n'
        elif ftype == "bool":
            return f'{indent}result["{field}"], offset = BinaryProtocol.read_bool(data, offset)\n'
        else:
            return f"{indent}# TODO: handle type {ftype}\n"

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
