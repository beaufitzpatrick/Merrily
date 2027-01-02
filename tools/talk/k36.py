import json,re
def key(w,t):
    h=5381
    for c in w+'|'+t: h=((h*33)&0xffffffff)^ord(c)
    d=''
    while h: h,r=divmod(h,36); d='0123456789abcdefghijklmnopqrstuvwxyz'[r]+d
    return d
