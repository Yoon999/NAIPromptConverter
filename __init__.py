import re

class NAIPromptConverter:
    DESCRIPTION = "Nai to Local Prompt Converter"

    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "prompt": ("STRING", {"multiline": True, "dynamicPrompts": False}),
            }
        }

    RETURN_TYPES = ("STRING",)
    RETURN_NAMES = ("converted prompt",)
    FUNCTION = "convert_prompt"
    CATEGORY = "utils/prompt"

    def convert_prompt(self, prompt):
        pattern_escape = r"(?<!\\)(\(.*?:\s*-?[0-9.]+\))|(?<!\\)(\()|(?<!\\)(\))"
        def escape_match(match):
            if match.group(1):
                return match.group(1)

            if match.group(2):
                return r"\("

            if match.group(3):
                return r"\)"

            return r""

        prompt = re.sub(pattern_escape, escape_match, prompt)

        pattern = r"(-?[0-9.]+)::(.*?)::"

        def replace_weight(match):
            weight = min(1.5, float(match.group(1)))
            tag = match.group(2)

            return f"({tag}:{weight})"

        return (re.sub(pattern, replace_weight, prompt),)


NODE_CLASS_MAPPINGS = {
    "NAIPromptConverter": NAIPromptConverter,
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "NAIPromptConverter": "NTL Converter",
}