import cv2,sys,numpy as np,json,subprocess as sp
f=sys.argv[1]; p=sp.Popen(['ffmpeg','-v','error','-i',f+'.mp4','-vf','transpose=2,scale=320:180:flags=area,format=gray','-f','rawvideo','-'],stdout=sp.PIPE,bufsize=1<<22); q=None;o=[]
while True:
    b=p.stdout.read(57600)
    if len(b)<57600: break
    x=np.frombuffer(b,np.uint8).astype(np.float32)
    if q is not None: o.append(np.abs(x-q).mean())
    q=x
o=np.array(o); c=[]
for i in range(3,len(o)-3):
    n=np.r_[o[i-3:i],o[i+1:i+4]]
    if o[i]>4.5 and o[i]>1.55*n.max(): c.append((round((i+1)/30,3),round(float(o[i]),1),round(float(n.max()),1)))
print(f,len(o)/30,len(c),c); json.dump([x[0] for x in c],open(f+'_cuts.json','w'))
