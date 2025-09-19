acer_grammar = r"""
    acer_module: ACER acer_card1 acer_card2 acer_card3 acer_card4? acer_card5? acer_card6? acer_card7? acer_card8? acer_card8a? acer_card9? acer_card10? acer_card11?

    ACER: "acer"

    acer_card1: acer_nendf acer_npend acer_ngend acer_nace acer_ndir SLASH?
    acer_card2: acer_iopt acer_iprint acer_itype acer_suff acer_nxtra acer_izaopt SLASH?
    acer_card3: acer_hk SLASH?
    acer_card4: (acer_iz acer_aw)+ SLASH?
    acer_card5: acer_matd acer_tempd SLASH?
    acer_card6: acer_newfor acer_iopp acer_ismooth SLASH?
    acer_card7: acer_thin1 acer_thin2 acer_thin3 SLASH?
    acer_card8: acer_matd acer_tempd acer_tname acer_nza SLASH?
    acer_card8a: acer_iza_list SLASH?
    acer_card9: acer_mti acer_nbint acer_mte acer_ielas acer_nmix acer_emax acer_iwt SLASH?
    acer_card10: acer_matd acer_tempd SLASH?
    acer_card11: acer_matd SLASH?

    // Define types used in cards
    acer_nendf: SIGNED_INT
    acer_npend: SIGNED_INT
    acer_ngend: SIGNED_INT
    acer_nace: SIGNED_INT
    acer_ndir: SIGNED_INT
    acer_iopt: SIGNED_INT
    acer_iprint: SIGNED_INT
    acer_itype: SIGNED_INT
    acer_suff: STRING
    acer_nxtra: SIGNED_INT
    acer_izaopt: SIGNED_INT
    acer_hk: STRING
    acer_matd: SIGNED_INT
    acer_tempd: FLOAT
    acer_newfor: SIGNED_INT
    acer_iopp: SIGNED_INT
    acer_ismooth: SIGNED_INT
    acer_thin1: FLOAT
    acer_thin2: FLOAT
    acer_thin3: SIGNED_INT
    acer_tname: STRING
    acer_nza: SIGNED_INT
    acer_mti: SIGNED_INT
    acer_nbint: SIGNED_INT
    acer_mte: SIGNED_INT
    acer_ielas: SIGNED_INT
    acer_nmix: SIGNED_INT
    acer_emax: FLOAT
    acer_iwt: SIGNED_INT
    acer_iz: SIGNED_INT
    acer_aw: FLOAT
    acer_iza_list: (acer_iz acer_aw)+
"""
