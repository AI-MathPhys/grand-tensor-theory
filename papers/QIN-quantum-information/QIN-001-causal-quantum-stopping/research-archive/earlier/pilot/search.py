import numpy as np
from itertools import product
def check(t):
 a,b=t
 A=np.diag([np.cos(a),np.cos(b)])
 B=np.array([[0,np.sin(b)],[np.sin(a),0]])
 keys=[A,B]
 w=np.diag([np.sin(b)**2,np.sin(a)**2])/(np.sin(b)**2+np.sin(a)**2)
 F=np.stack([(j@i).T.reshape(-1) for i,j in product(keys,repeat=2)],1)
 G=np.linalg.inv(F);M=G@np.kron(np.eye(2),w)@G.T
 return np.linalg.eigvalsh(M.reshape(2,2,2,2).transpose(0,3,2,1).reshape(4,4))[0],M,1/np.linalg.eigvalsh(M)[-1]
for t in [(0.2,0.8),(np.arcsin(3/5),np.pi/2),(np.arcsin(3/5),np.arcsin(4/5)),(np.pi/6,np.pi/3),(np.pi/4,np.pi/2)]:
 print(t,check(t))
