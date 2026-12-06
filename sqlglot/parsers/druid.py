from __future__ import annotations

from sqlglot.helper import mypyc_attr
from sqlglot.parser import Parser


@mypyc_attr(allow_interpreted_subclasses=True)
class DruidParser(Parser):
    FUNCTION_PARSERS = {
        **Parser.FUNCTION_PARSERS,
        "JSON_VALUE": lambda self: self._parse_json_value(),
    }
