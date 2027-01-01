"""Keep only the different pictures of a recording (VF= rotate/crop filter). RAW=<dir> python3 uniq.py <file> <from s> <to s>"""
import os,sys,subprocess as sp,numpy as np,cv2,json
f,a,b=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); D=os.environ['RAW']+'/'; O=D+f+'_u/'; os.makedirs(O,exist_ok=True)
p=sp.Popen(['ffmpeg','-v','error','-ss',str(max(0,a-.5/30)),'-i',D+f+'.mp4','-an','-t',str(b-a),'-vf',os.environ.get('VF','transpose=2')+',hqdn3d=1.2:1:0:0','-f','rawvideo','-pix_fmt','bgr24','-'],stdout=sp.PIPE,bufsize=1<<25)
i=round(a*30); q=None; last=-9; K=[]
while 1:
    s=p.stdout.read(1920*1080*3)
    if len(s)<1920*1080*3: break
    x=np.frombuffer(s,np.uint8).reshape(1080,1920,3); g=cv2.resize(x,(480,270),interpolation=cv2.INTER_AREA).astype(np.int16)
    if (99 if q is None else np.abs(g-q).mean())>.4 or i-last>=4: cv2.imwrite(O+f'{i}.jpg',x,[1,97]); last=i; K.append(i)
    q=g; i+=1
json.dump(K,open(O+f'k{a}.json','w')); print(len(K),'pictures in',b-a,'s')
