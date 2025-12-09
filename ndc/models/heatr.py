from pydantic import BaseModel, Field, Json

"""
   !---input specifications (free format)---------------------------
   !
   ! card 1
   !    nendf    unit for endf tape
   !    nin      unit for input pendf tape
   !    nout     unit for output pendf tape
   !    nplot    unit for graphical check output
   ! card 2
   !    matd     material to be processed
   !    npk      number of partial kermas desired (default=0)
   !    nqa      number of user q values (default=0)
   !    ntemp    number of temperatures to process
   !             (default=0, meaning all on pendf)
   !    local    0/1=gamma rays transported/deposited locally
   !             (default=0)
   !    iprint   print (0 min, 1 max, 2 check) (default=0)
   !    break    displacement energy for damage
   !             (default from built-in table)
   ! card 3      for npk gt 0 only
   !    mtk      mt numbers for partial kermas desired
   !             total (mt301) will be provided automatically.
   !             partial kerma for reaction mt is mt+300
   !             and may not be properly defined unless
   !             a gamma file for mt is on endf tape.
   !             special values allowed--
   !               303   non-elastic (all but mt2)
   !               304   inelastic (mt51 thru 91)
   !               318   fission (mt18 or mt19, 20, 21, 38)
   !               401   disappearance (mt102 thru 120)
   !               442   total photon ev-barns
   !               443   total kinematic kerma (high limit)
   !             damage energy production values--
   !               444   total
   !               445   elastic (mt2)
   !               446   inelastic (mt51 thru 91)
   !               447   disappearance (mt102 thru 120)
   !          cards 4 and 5 for nqa gt 0 only
   ! card 4
   !    mta      mt numbers for users q values
   ! card 5
   !    qa       user specified q values (ev)
   !               (if qa.ge.99.e6, read in variable qbar
   !                  for this reaction)
   ! card 5a     variable qbar (for reactions with qa flag only)
   !    qbar      tab1 record giving qbar versus e (1000 words max)
   !
   !-------------------------------------------------------------------
"""


class HeatrCard1(BaseModel):
    nendf: int
    nin: int
    nout: int
    nplot: int = Field(default=0)


class HeatrCard2(BaseModel):
    matd: int
    npk: int = Field(default=0)
    nqa: int = Field(default=0)
    # default is actually 0, but sets it to 100 if ntemp=0
    # for clarity we make this default explicit
    ntemp: int = Field(default=100)
    local: int = Field(default=0)
    iprint: int = Field(default=0)
    edbreak: float = Field(default=0.0)



class HeatrCard3(BaseModel):
    # mts for partial kermas
    mtk: list[int]


class HeatrCard4(BaseModel):
    # mts for q values
    mta: list[int]


class HeatrCard5(BaseModel):
    # q values
    qa: list[float]


class HeatrCard5a(BaseModel):
    qbar: list[float]

class HeatrModel(BaseModel):
    card1: HeatrCard1
    card2: HeatrCard2
    card3: HeatrCard3
    card4: HeatrCard4
    card5: HeatrCard5
    card5a: HeatrCard5a
