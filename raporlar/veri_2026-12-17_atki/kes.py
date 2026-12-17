import sys
from rembg import remove, new_session
from PIL import Image
s=new_session('isnet-general-use')
for k in ['baykus','kedi','marti','sincap']:
    im=Image.open(f'/mnt/user-data/uploads/Downloads/de_atki_{k}_3_ham.webp').convert('RGB')
    out=remove(im,session=s).resize((512,512),Image.LANCZOS)
    out.save(f'{k}_3.webp','WEBP',quality=90,method=6)
    print(k,out.getbbox())
