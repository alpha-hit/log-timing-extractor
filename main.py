import re,glob
open('/output/'+(f:=glob.glob('/input/*')[0])[7:-2]+'out','w').write(str(sum(map(int,re.findall('took=(\\d+)ms',open(f).read())))))