"""python3 covers_rw.py <cut-out without ending> <clips dir> <out dir> -> four 1080x1920 covers (needed parts inside y 150-1450)"""
import sys,os,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
AN,CL,OU=sys.argv[1:4]; H0=os.path.dirname(os.path.abspath(__file__))+'/../episode_jaati'; os.makedirs(OU,exist_ok=True)
c=cv2.imread(AN+'.jpg')[...,::-1].copy(); a=cv2.imread(AN+'.png',0).astype(np.float32)/255; r=np.where((a>.5).sum(1)>40)[0][0]; cx=int(np.where((a[r+20:r+220]>.5).sum(0)>60)[0].mean())
_A=[CL,OU]; _c=open(H0+'/covers.py').read(); exec(_c[_c.index('import subprocess as sp'):_c.index('# cover 1')])
V='crop=ih*1.62:ih'
im=base(grab(FT+'02_paper.mp4',3.4,V+':iw*.2:0'),500,1150,1.25); T(im,'pizza map पर दिखता है,',345,104); T(im,'NEET का paper किस गली से निकला?',478,112,IK,YL); cutout(im,262,1150,500,760,0,760); T(im,'Chargesheet में',1262,104); T(im,'सरकारी अफ़सर: 0',1408,140,WT,RD); fin(im,1,512)
im=base(grab(FT+'14_clerk.mp4',3.6,V+':iw*.12:0'),500,1150,1.3,top=True); T(im,'“बेटा, मैं सामने खड़ा हूँ”',345,112); T(im,'“पर काग़ज़ दिखाइए!”',480,120,IK,YL); cutout(im,880,1150,430,760,560,1080); T(im,'एक साल में voter list से',1262,100); T(im,'क़रीब 6 करोड़ नाम हटे!',1408,140,WT,RD); fin(im,2,512)
im=base(grab(FT+'07_worker.mp4',2.5,V+':iw*.2:0'),500,1150,1.25,top=True); T(im,'मज़दूरी बढ़ी: 1 दिन में',345,112); T(im,'ज़मानत मिली: 8 महीने में!',480,118,IK,YL); cutout(im,240,1150,460,760,0,700); T(im,'महीना 30 दिन का,',1262,104); T(im,'तनख़्वाह 20 दिन की!',1408,140,WT,RD); fin(im,3,512)
im=base(grab(FT+'17_seats.mp4',3.4,V),500,1150,1.45); T(im,'महिला आरक्षण, या वो रिश्तेदार',345,104); T(im,'जो कहे: “बस पाँच मिनट!”',480,122,IK,YL); cutout(im,300,1150,560,760,0,900); T(im,'850 सांसद: सवाल बढ़ेंगे,',1262,100); T(im,'या canteen का bill?',1408,136,WT,RD); fin(im,4,512)
