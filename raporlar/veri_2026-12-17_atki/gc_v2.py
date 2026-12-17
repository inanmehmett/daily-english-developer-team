import cv2, numpy as np
from rembg import remove, new_session
from PIL import Image
s=new_session('isnet-general-use')
for k in ['baykus','marti']:
    src=Image.open(f'/mnt/user-data/uploads/Downloads/de_atki_{k}_3_ham_v2.webp').convert('RGB')
    a=np.array(remove(src,session=s))[:,:,3]
    img=cv2.cvtColor(np.array(src),cv2.COLOR_RGB2BGR); H,W=a.shape
    m=np.full((H,W),cv2.GC_PR_BGD,np.uint8)
    # gövde bölgesi: rembg'nin baş genişliği kadar, alta kadar
    ys,xs=np.where(a>128); top=ys.min()
    cols=xs[ys<top+int(.35*H)]; x0,x1=cols.min(),cols.max()
    w=x1-x0; bx0=max(0,x0-int(.15*w)); bx1=min(W,x1+int(.15*w))
    m[int(top+.3*H):,bx0:bx1]=cv2.GC_PR_FGD
    m[a>200]=cv2.GC_FGD
    # kesin arka plan: üst köşeler ve yanlar
    m[:int(.25*H),:int(.12*W)]=cv2.GC_BGD; m[:int(.25*H),-int(.12*W):]=cv2.GC_BGD
    m[:, :max(1,bx0-int(.05*W))][m[:, :max(1,bx0-int(.05*W))]!=cv2.GC_FGD]=cv2.GC_BGD
    r=m[:, min(W-1,bx1+int(.05*W)):]; r[r!=cv2.GC_FGD]=cv2.GC_BGD
    bg=np.zeros((1,65),np.float64); fg=np.zeros((1,65),np.float64)
    cv2.grabCut(img,m,None,bg,fg,6,cv2.GC_INIT_WITH_MASK)
    alpha=np.where((m==cv2.GC_FGD)|(m==cv2.GC_PR_FGD),255,0).astype(np.uint8)
    alpha=cv2.morphologyEx(alpha,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8))
    # en büyük bileşen
    n,l,st,_=cv2.connectedComponentsWithStats(alpha); big=1+np.argmax(st[1:,4]); alpha=np.where(l==big,255,0).astype(np.uint8)
    # delikleri doldur
    ff=alpha.copy(); h2=np.zeros((H+2,W+2),np.uint8); cv2.floodFill(ff,h2,(0,0),255); alpha=alpha|cv2.bitwise_not(ff)
    alpha=cv2.GaussianBlur(alpha,(3,3),0)
    rgba=np.dstack([np.array(src),alpha])
    Image.fromarray(rgba).resize((512,512),Image.LANCZOS).save(f'{k}_3.webp','WEBP',quality=90,method=6)
    print(k,'ok',bx0,bx1,top)
