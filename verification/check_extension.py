import numpy as np
from scipy.linalg import expm
X=np.array([[0,1],[1,0]],complex)
Z=np.diag([1.,-1.])
A=np.array([[0,1],[0,0]],complex)
I=np.eye(2)
for B in (8,16,32,64):
    H=B*X/2
    Q=A.conj().T@A
    generator=np.kron(A.conj(),A)-(np.kron(I,Q)+np.kron(Q.T,I))/2-1j*(np.kron(I,H)-np.kron(H.T,I))
    h=.01/B**2
    s=expm(h*generator)[3,3].real
    assert 1-s>=h/2
    assert abs(1-s-h)<=4.5*B**2*h**2
    J=int(B**2/8)
    assert np.linalg.norm(H,2)+np.sqrt(J)<=B
    print('budget and scaled survival loss',B,(1-s)/h)
