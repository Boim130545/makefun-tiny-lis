from bisect import*
import os
d=os.listdir("/input")[0];*I,=map(int,open("/input/"+d).read().split())
o=[];i=1
while i<len(I):
 n=I[i];t=[];i+=1
 for x in I[i:i+n]:k=bisect_left(t,x);t[k:k+1]=[x]
 i+=n;o.append(str(len(t)))
open("/output/"+d[:-3]+".out","w").write("\n".join(o)+"\n")
