from __future__ import annotations

from sqlglot import generator
from sqlglot.helper import mypyc_attr


@mypyc_attr(allow_interpreted_subclasses=True)
class PRQLGenerator(generator.Generator):
    AFTER_HAVING_MODIFIER_TRANSFORMS = generator.AFTER_HAVING_MODIFIER_TRANSFORMS
