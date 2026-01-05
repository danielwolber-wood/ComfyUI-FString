from .fstring_node import SimpleFStringNode

NODE_CLASS_MAPPINGS = {
    "SimpleFStringNode": SimpleFStringNode
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "SimpleFStringNode": "Simple F-String"
}

WEB_DIRECTORY = "./js"

__all__ = ["NODE_CLASS_MAPPINGS", "NODE_DISPLAY_NAME_MAPPINGS", "WEB_DIRECTORY"]