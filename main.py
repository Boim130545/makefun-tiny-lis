from bisect import*;import glob,os
for f in glob.glob('/input/*'):
 d=[*map(int,open(f).read().split())]
 if d:
  T,i,o=d[0],1,[]
  for _ in range(T):
   n=d[i];a=d[i+1:i+1+n];i+=n+1;t=[]
   for x in a:k=bisect_left(t,x);t[k:k+1]=[x]
   o.append(str(len(t)))
  open('/output/'+os.path.basename(f)[:-3]+'.out','w').write('\n'.join(o)+'\n')
