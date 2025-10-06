from pydantic import BaseModel, Field, Json

"""
   !---input specifications (free format)---------------------------
   !
   ! card 1
   !    nendf    unit for endf tape
   !    npend    unit for pendf tape
   ! card 2
   !    tlabel   66 character label for new pendf tape
   !             delimited with quotes, ended with /.
   ! card 3
   !    mat      material to be reconstructed
   !    ncards   number of cards of descriptive data for new mf1
   !             (default=0)
   !    ngrid    number of user energy grid points to be added.
   !             (default=0)
   ! card 4
   !    err      fractional reconstruction tolerance used when
   !             resonance-integral error criterion (see errint)
   !             is not satisfied.
   !    tempr    reconstruction temperature (deg kelvin)
   !             (default=0)
   !    errmax   fractional reconstruction tolerance used when
   !             resonance-integral error criterion is satisfied
   !             (errmax.ge.err, default=10*err)
   !    errint   maximum resonance-integral error (in barns)
   !             per grid point (default=err/20000)
   !             (note: the max cross section difference for
   !             linearization, errlim, and for reconstruction,
   !             errmin, are also tied to errint.  to get maximum
   !             accuracy, set errint to a very small number.
   !             for economical production, use the defaults.)
   ! card 5
   !    cards    ncards of descriptive comments for mt451
   !             each card delimited with quotes, ended with /.
   ! card 6
   !    enode    users energy grid points
   !
   !     cards 3, 4, 5, 6 must be input for each material desired
   !     mat=0/ terminates execution of reconr.
   !
   !-------------------------------------------------------------------
"""


class ReconrCard1(BaseModel):
    nendf: int
    npend: int


class ReconrCard2(BaseModel):
    tlabel: str


class ReconrCard3(BaseModel):
    mat: int
    ncards: int = Field(default=0)
    ngrid: int = Field(default=0)


class ReconrCard4(BaseModel):
    err: float
    tempr: float = Field(default=0.0)
    errmax: float = Field(default_factory=lambda data: data["err"] * 10)
    errint: float = Field(default_factory=lambda data: data["err"] / 20000)


class ReconrCard5(BaseModel):
    cards: list[str]


class ReconrCard6(BaseModel):
    enode: list[float]


# because reconr can repeat cards 3,4,5 and 6
# we store this as a subcard
class ReconrSubCard(BaseModel):
    card3: ReconrCard3
    card4: ReconrCard4
    card5: ReconrCard5 = Field(default=ReconrCard5(cards=[]))
    card6: ReconrCard6 = Field(default=ReconrCard6(enode=[]))


class ReconrModel(BaseModel):
    card1: ReconrCard1
    card2: ReconrCard2
    cards: list[ReconrSubCard]
