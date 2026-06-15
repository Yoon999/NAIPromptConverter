import re

class NAIPromptConverter:
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "type": ("STRING", {"multiline": True, "dynamicPrompts": False}),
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
            weight = match.group(1)
            tag = match.group(2)

            return f"({tag}:{weight})"

        return (re.sub(pattern, replace_weight, prompt),)


NODE_CLASS_MAPPINGS = {
    "NAIPromptConverter": NAIPromptConverter,
}

NODE_DISPLAY_MAPPINGS = {
    "NAIPromptConverter": "NAI to Local Prompt Converter",
}


def main():
    tag = "(ame \(uten cancel\), cluseller, taowu \(20809\), quasarcake, sy4, z3zz4:0.6), (ramanda, na tarapisu153:0.8), difman"
    npc = NAIPromptConverter()
    result = npc.convert_prompt(prompt=tag)
    print(result)


if __name__ == '__main__':
    main()