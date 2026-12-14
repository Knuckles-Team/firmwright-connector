"""What the Firmwright surface declares: tool use, links, data locations and roles.

The SDK serves these as the `ontology://` contracts resource and answers "how
do I do task X" from them. Every tool is called by a step and named by a link.
The declarations live one module per resource in the `contracts` package;
this module re-exports the four served tuples.
"""

from .contracts import CONTRACTS, LINKS, LOCATIONS, ROLES

__all__ = ("CONTRACTS", "LINKS", "LOCATIONS", "ROLES")
