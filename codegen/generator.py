"""Code generator for RPC interface using Jinja2 templates."""

import json
import re
from pathlib import Path
from jinja2 import Environment, FileSystemLoader, select_autoescape

class CodeGenerator:
    """Generate Python code from interface definition using Jinja2."""

    def __init__(self, interface_file: str):
        """Initialize generator with interface file and setup Jinja2."""

        with open(interface_file) as f:
            self.interface = json.load(f)

        # Setup Jinja2 environment
        template_dir = Path(__file__).parent / "templates"
        self.env = Environment(
            loader=FileSystemLoader(template_dir),
            autoescape=select_autoescape(["jinja2"]),
            trim_blocks=True,
            lstrip_blocks=True,
        )

        # Register custom filters
        self.env.filters["param_kwargs"] = self._param_kwargs

    @staticmethod
    def _param_kwargs(params):
        """Convert parameter list to kwargs format for RPC call."""
        if not params:
            return ""
        names = [p["name"] for p in params]
        return ", " + ", ".join(f"{n}={n}" for n in names)

    def _extract_types(self):
        """Extract all unique types from interface methods."""
        types_set = set()
        # Extract types from parameters
        for method in self.interface.get("methods", []):
            for param in method.get("params", []):
                types_set.add(param.get("type"))
            # Extract types from return fields
            returns = method.get("returns", {})
            if returns.get("type") == "object":
                for field_type in returns.get("fields", {}).values():
                    types_set.add(field_type)
        return sorted(list(types_set))

    def _get_type_mapping(self):
        """Map types to their BinaryProtocol serialization methods."""
        return {
            "int": "write_int",
            "str": "write_string",
            "bytes": "write_bytes",
            "bool": "write_bool",
        }

    def generate_client(self, output_file: str) -> None:
        """Generate client code from interface using template."""
        template = self.env.get_template("client.jinja2")
        context = {
            "service_name": self.interface["service"],
            "methods": self.interface["methods"],
        }
        code = template.render(context)

        with open(output_file, "w") as f:
            f.write(code)

    def generate_server_handler(self, output_file: str) -> None:
        """Generate server handler stubs using template."""

        template = self.env.get_template("server.jinja2")
        context = {
            "service_name": self.interface["service"],
            "methods": self.interface["methods"],
        }
        code = template.render(context)

        with open(output_file, "w") as f:
            f.write(code)

    def generate_docs(self, output_file: str) -> None:
        """Generate API documentation using template."""

        template = self.env.get_template("docs.jinja2")
        context = {
            "service_name": self.interface["service"],
            "version": self.interface.get("version", "1.0"),
            "methods": self.interface["methods"],
        }
        doc = template.render(context)

        with open(output_file, "w") as f:
            f.write(doc)

    def generate_serializers(self, output_file: str) -> None:
        """Generate type-specific serializers using template."""

        template = self.env.get_template("serializers.jinja2")
        context = {
            "methods": self.interface["methods"],
            "types": self._extract_types(),
            "type_mapping": self._get_type_mapping(),
        }
        code = template.render(context)

        with open(output_file, "w") as f:
            f.write(code)
