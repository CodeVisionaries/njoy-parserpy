moder_grammar = r"""
    moder_module: MODER moder_card1 moder_card2? moder_card3?

    MODER: "moder"

    moder_card1: moder_nin moder_nout SLASH?
    moder_card2: moder_tpid SLASH?
    moder_card3: moder_nin moder_matd SLASH?

    moder_nin: SIGNED_INT
    moder_nout: SIGNED_INT
    moder_tpid: STRING
    moder_matd: SIGNED_INT
"""
