from __future__ import annotations

from sqlglot.helper import mypyc_attr
from sqlglot.parsers.trino import TrinoParser


@mypyc_attr(allow_interpreted_subclasses=True)
class DuneParser(TrinoParser):
    pass
