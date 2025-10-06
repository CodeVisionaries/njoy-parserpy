from pydantic import BaseModel, Field, Json

"""
   !---input specifications (free format)---------------------------
   !
   ! card 1
   !    nendf    input endf tape (for thermal nubar only)
   !    nin      input pendf tape
   !    nout     output pendf tape
   ! card 2
   !    mat1     material to broadened and thinned
   !    ntemp2   number of final temperatures (default=1)
   !    istart   restart (0 no, 1 yes, default 0)
   !    istrap   bootstrap (0 no, 1 yes, default 0
   !    temp1    starting temperature from nin (default=0K)
   ! card 3
   !    errthn   fractional tolerance for thinning
   !    thnmax   max.energy for broadening and thinning
   !             (default = 0, but see comments below)
   !    errmax   fractional tolerance used when integral criterion
   !             is satisfied (same usage as in reconr)
   !             (errmax.ge.errthn, default=10*errthn)
   !    errint   parameter to control integral thinning
   !             (usage as in reconr) (default=errthn/20000)
   !             set very small to turn off integral thinning.
   !      (A good choice for the convergence parameters
   !       errthn, errmax, and errint is the same set of
   !       values used in reconr)
   ! card 4
   !    temp2    final temperatures (deg Kelvin)
   ! card 5
   !    mat1     next MAT number to be processed with these
   !             parameters.  Terminate with mat1=0.
"""


class BroadrCard1(BaseModel):
    nendf: int
    nin: int
    nout: int


class BroadrCard2(BaseModel):
    mat1: int
    ntemp2: int = Field(default=1)
    istart: int = Field(default=0)
    istrap: int = Field(default=0)
    temp1: float = Field(default=0.0)


class BroadrCard3(BaseModel):
    errthn: float
    thnmax: float = Field(default=0.0)
    errmax: float = Field(default_factory=lambda data: data["errthn"] * 10)
    errint: float = Field(default_factory=lambda data: data["errthn"] / 20000)


class BroadrCard4(BaseModel):
    temp2: list[float]


class BroadrCard5(BaseModel):
    mat1: int


class BroadrModel(BaseModel):
    card1: BroadrCard1
    card2: BroadrCard2
    card3: BroadrCard3
    card4: BroadrCard4
    card5: BroadrCard5
