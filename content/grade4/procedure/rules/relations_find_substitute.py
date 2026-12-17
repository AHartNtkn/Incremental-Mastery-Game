"""Grade 4: relations_find_substitute's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

The method answers relations_find's question, so its result rule and its way of reading statements are
relations_find's (rules/relations_find.py). Its own step writes the asked-for expression another way: with the
definitions of defined names put in (so it may still hold names), collected, with given or found amounts put in,
or worked out.
"""
import importlib.util as _iu
import pathlib as _pl

_spec = _iu.spec_from_file_location("rules_relations_find_shared", _pl.Path(__file__).with_name("relations_find.py"))
_rf = _iu.module_from_spec(_spec)
_spec.loader.exec_module(_rf)

RULES = {
    "relations_find_substitute": {
        "result": dict(_rf.RULES["relations_find"]["result"]),
        "relate": {
            "words": "the asked-for expression, or a part of it, written another way, as a statement \"left = "
                     "right\": with the definitions of the names the relations define put in for those names and "
                     "like names collected, or with given or already found amounts put in for names, or worked out "
                     "to one amount; it must follow from the relations, the given amounts and what earlier steps found",
            "check": _rf._relate,
        },
    },
}
