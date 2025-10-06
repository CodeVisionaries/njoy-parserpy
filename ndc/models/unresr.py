from pydantic import BaseModel, Field, Json

"""
   !---input specifications (free format)---------------------------
   !
   ! card 1
   !   nendf   unit for endf tape
   !   nin     unit for input pendf tape
   !   nout    unit for output pendf tape
   ! card 2
   !   matd    material to be processed
   !   ntemp   no. of temperatures (default=1)
   !   nsigz   no. of sigma zeroes (default=1)
   !   iprint  print option (0=min, 1=max) (default=0)
   ! card 3
   !   temp    temperatures in Kelvin (including zero)
   ! card 4
   !   sigz    sigma zero values (including infinity)
   !       cards 2, 3, 4 must be input for each material desired
   !       matd=0/ terminates execution of unresr.
   !
   !--------------------------------------------------------------------
"""


class UnresrCard1(BaseModel):
    nendf: int
    nin: int
    nout: int


class UnresrCard2(BaseModel):
    matd: int
    ntemp: int = Field(default=1)
    nsigz: int = Field(default=1)
    iprint: int = Field(default=0)


class UnresrCard3(BaseModel):
    temp: list[float]


class UnresrCard4(BaseModel):
    sigz: list[float]


class UnresrModel(BaseModel):
    card1: UnresrCard1
    card2: UnresrCard2
    card3: UnresrCard3
    card4: UnresrCard4
