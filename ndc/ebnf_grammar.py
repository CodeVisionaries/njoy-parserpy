from .grammars import acer_grammar, broadr_grammar, moder_grammar


full_grammar = rf"""
  deck: module* "stop"

  module: moder_module | broadr_module

  {acer_grammar}

  {broadr_grammar}

  {moder_grammar}

  COMMENT: "--" /[^\n]/*  // Match comments starting with --
  SLASH: "/"

  BOOL_AS_INT: "0"|"1"

  %import common.WS
  %import common.NEWLINE          -> _NL
  %import common.ESCAPED_STRING   -> STRING
  %import common.INT              -> INT
  %import common.SIGNED_INT       -> SIGNED_INT
  %import common.SIGNED_FLOAT     -> FLOAT
  %import common.SIGNED_NUMBER    -> NUMBER
  %ignore WS
  %ignore COMMENT
"""
