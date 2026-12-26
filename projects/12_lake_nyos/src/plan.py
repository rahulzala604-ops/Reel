import json,os
from kd import TM,FPS
START=[('village_night',0),('where',1),('huts',2),('morning',5),('flies',10),('bombcard',11),('d3_night',13),('two_lakes',14),('question',16),('title',18),('d3_day',19),('crater',20),('young',21),('depth',22),('bluewater',23),('villages',24),('dayvillage',25),('cutaway',27),('layers',30),('litre',33),('bottle',34),('sleeping',36),
('monoun_map',38),('monoun_road',39),('ignored',40),('sigurdsson',41),('sidecut',43),('filed',44),('filling',45),('calendar',46),('evening',47),('rumble',48),('whitecloud',49),('d3_erupt',50),('valley_fog',53),('co2card',55),('d3_flow',56),('lampsout',57),('witness',59),('padosi',63),('motorcycle',64),('flyquote',65),('count',66),('empty4',68),('suspects',69),('coldred',70),('d3_red',72),
('teams',73),('fizz',74),('rust',76),('bmj',77),('smell',79),('science',81),('limnic',82),('who',83),('landslide',84),('otherways',85),('agyaat',87),('ignored37',88),('refill',90),('empty_how',91),
('raft',92),('fountain',94),('three_pipes',95),('d3_blue',97),('camps',98),('candles',99),('ask2',100),('kivu_map',101),('goma',102),('timeline',103),('flat',104),('quiet',105),('two_dates',106),('d3_day2',107),('cap',108),('lastq',109),('forest',110),('unsolved',111),('next',112)]
END=810.5
F=[0]+[round((TM[l]['s']-.14)*FPS) for _,l in START[1:]]+[round(END*FPS)]
SC=[(n,F[i],F[i+1]) for i,(n,_) in enumerate(START)]
if __name__=='__main__':print([(n,round((b-a)/30,1)) for n,a,b in SC])
