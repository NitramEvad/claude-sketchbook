import math, datetime as dt
def elev(t, lat, lon):
    day=t.timetuple().tm_yday; h=t.hour+t.minute/60
    g=2*math.pi/365*(day-1+(h-12)/24)
    eot=229.18*(0.000075+0.001868*math.cos(g)-0.032077*math.sin(g)-0.014615*math.cos(2*g)-0.040849*math.sin(2*g))
    d=0.006918-0.399912*math.cos(g)+0.070257*math.sin(g)-0.006758*math.cos(2*g)+0.000907*math.sin(2*g)-0.002697*math.cos(3*g)+0.00148*math.sin(3*g)
    ha=math.radians((h*60+eot+4*lon)/4-180); la=math.radians(lat)
    cz=math.sin(la)*math.sin(d)+math.cos(la)*math.cos(d)*math.cos(ha)
    return 90-math.degrees(math.acos(max(-1,min(1,cz))))
PLACES={'Bangkok':(13.75,100.50,7),'El Nido':(11.18,119.39,8),'Auckland':(-36.85,174.76,13),'Queenstown':(-45.03,168.66,13)}
def daylight(date,place):
    lat,lon,off=PLACES[place]
    t0=dt.datetime(date.year,date.month,date.day)-dt.timedelta(hours=off)
    mins=[elev(t0+dt.timedelta(minutes=m),lat,lon) for m in range(1440)]
    up=[m for m in range(1440) if mins[m]>-0.833]
    civ=[m for m in range(1440) if mins[m]>-6]
    return up[0],up[-1],len(up),civ[0],civ[-1],mins
if __name__=='__main__':
    for p in PLACES:
        r=daylight(dt.date(2026,12,20),p); f=lambda m:f"{m//60:02d}:{m%60:02d}"
        print(p,f(r[0]),f(r[1]),f(r[2]),'civil',f(r[3]),f(r[4]))
