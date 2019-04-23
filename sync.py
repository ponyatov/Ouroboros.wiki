PYC = '~/pyc/wiki'
OUR = '~/Ouroboros/wiki'

import os,sys,re

for i in re.findall(r'[a-zA-Z0-9.]+', open(sys.argv[1]).read()):
	CMD = 'rsync %s/%s %s/%s' % (PYC,i,OUR,i)
	print CMD, ; print os.system(CMD)

