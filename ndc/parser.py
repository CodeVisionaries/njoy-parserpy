import re

from .parsers import (
    BaseParser,
    ModerParser,
    BroadrParser,
    UnresrParser,
    ReconrParser,
    HeatrParser,
)


def create_module_parsers(cb=None):
    return {
        "moder": ModerParser(callback=cb),
        "acer": BaseParser(callback=cb),
        "reconr": ReconrParser(callback=cb),
        "broadr": BroadrParser(callback=cb),
        "thermr": BaseParser(callback=cb),
        "groupr": BaseParser(callback=cb),
        "errorr": BaseParser(callback=cb),
        "viewr": BaseParser(callback=cb),
        "heatr": HeatrParser(callback=cb),
        "gaspr": BaseParser(callback=cb),
        "wimsr": BaseParser(callback=cb),
        "unresr": UnresrParser(callback=cb),
        "gaminr": BaseParser(callback=cb),
        "ccccr": BaseParser(callback=cb),
        "resxsr": BaseParser(callback=cb),
        "matxsr": BaseParser(callback=cb),
        "powr": BaseParser(callback=cb),
        "plotr": BaseParser(callback=cb),
        "purr": BaseParser(callback=cb),
        "mixr": BaseParser(callback=cb),
        "leapr": BaseParser(callback=cb),
    }


class Parser:
    def parse(self, content: str, cb=None) -> list[tuple[str, dict]]:
        module_parsers = create_module_parsers(cb=cb)
        mods = "|".join([x for x in module_parsers.keys()])
        # NJOY supports writing module names in quotes
        # see test_decks/input_76
        quoted_mods = "|".join([f"'{x}'" for x in module_parsers.keys()])
        pattern = rf"(?m)^\s*({mods}|{quoted_mods})\s*(?:\/.*)?$[\s\S]*?(?=\n\s*({mods}|{quoted_mods}|stop|$))"

        # strip out comments first
        filtered_content = "\n".join(
            line for line in content.splitlines() if not line.strip().startswith("--")
        )

        matches = re.finditer(pattern, filtered_content)

        sections = []
        for match in matches:
            module_name = match.group(1).replace("'", "")
            module_content = match.group(0).strip()
            relevant_content = re.sub(
                rf"(?m)^\s*({mods}|{quoted_mods}|stop)\s*(?:\/.*)?$", "", module_content
            ).strip()
            mod_parser = module_parsers.get(module_name)
            mod_data = mod_parser.parse(relevant_content)
            sections.append((module_name, mod_data))

        return sections
