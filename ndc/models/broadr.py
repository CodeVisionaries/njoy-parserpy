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
    tapeid: str | None


class BroadrCard3(BaseModel):
    items: list[tuple[int, int]] | None


class BroadrModel(BaseModel):
    card1: BroadrCard1
    card2: BroadrCard2 | None
    card3: BroadrCard3 | None
    card4: BroadrCard4 | None
    card5: BroadrCard5 | None
