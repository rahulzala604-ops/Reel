import json,os
from kd import TM,FPS
# scene name -> first script line (3D scenes start with "d3")
START=[('d3_room',0),('claims',2),('bachcha',4),('river',7),('mystery',10),('order1628',14),('scale',17),('d3_throne',19),('rubies',21),('delhi',23),('persia',26),('sack',27),('loot',29),('caravan',31),('blood',34),('years',36),('shuja',39),('kashmir',42),('ranjit',45),('lahore1839',50),('company',53),('table1849',55),('treaty',56),('dalhousie',59),('medea',60),('expo',61),('d3_cut',64),('crowns',67),('court',68),('camilla',70),('route',71),('d3_end',73)]
END=453.0
F=[0]+[round((TM[l]['s']-.14)*FPS) for _,l in START[1:]]+[round(END*FPS)]
SC=[(n,F[i],F[i+1]) for i,(n,_) in enumerate(START)]
if __name__=='__main__':
    json.dump({n:[a,b,b-a] for n,a,b in SC},open(os.path.dirname(__file__)+'/../build/plan.json','w'));print([(n,round((b-a)/30,1)) for n,a,b in SC])
