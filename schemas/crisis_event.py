from pydantic import BaseModel,Field
from typing import Optional,Literal

class CrisisEvent(BaseModel):
    ## define the crisis attribute
    district:Literal[
        "Colombo", "Gampaha","Kandy", "Kalutara","Galle",
        "Badulla","Klaniya","Kolonnawa","Kitulgala","Kaduwela",
        "Wattala","Matara","Ja-Ela","Ratnapura","Wellampitiya",
        "NuwaraEliya","Kegalle","Knuckles"
    ]
    flood_level_meters:Optional[float]=None
    victim_count:Optional[int]=Field(default=0,ge=0)
    main_need:Optional[str]=None
    status:Literal[
        "Critical","Warning","Stable"
    ]


