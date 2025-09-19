from lark import Lark

from .ebnf_grammar import full_grammar

njoy_parser = Lark(full_grammar, start="deck", parser="lalr")
