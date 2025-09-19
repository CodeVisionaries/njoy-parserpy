broadr_grammar = r"""
    broadr_module: BROADR broadr_card1 broadr_card2 broadr_card3 broadr_card4+ broadr_card5?

    BROADR: "broadr"

    broadr_card1: broadr_nendf broadr_nin broadr_nout SLASH?
    broadr_card2: broadr_mat broadr_ntemp broadr_istart broadr_istrap broadr_temp SLASH?
    broadr_card3: broadr_errthn (SLASH | broadr_thnmax) (SLASH | broadr_errmax) (SLASH | broadr_errint) SLASH?
    broadr_card4: broadr_temp2_list SLASH?
    broadr_card5: broadr_mat SLASH?

    // Define types used in cards
    broadr_nendf: SIGNED_INT
    broadr_nin: SIGNED_INT
    broadr_nout: SIGNED_INT

    broadr_mat: SIGNED_INT
    broadr_ntemp: INT
    broadr_istart: BOOL_AS_INT
    broadr_istrap: BOOL_AS_INT
    broadr_temp: NUMBER

    broadr_errthn: FLOAT
    broadr_thnmax: FLOAT
    broadr_errmax: FLOAT
    broadr_errint: FLOAT

    broadr_temp2_list: broadr_temp (" " broadr_temp)*
"""
