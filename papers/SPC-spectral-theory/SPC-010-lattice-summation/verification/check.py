"""Check the angular coefficients independently of the finite lattice cutoff."""
import mpmath as mp

mp.mp.dps = 46
for r in (1, 2, 3):
    a, b = mp.mpf(r)/2, mp.mpf(4-r)/2
    # x=sin(theta)^2 avoids endpoint singularities in the beta density.
    def density(theta):
        s, c = mp.sin(theta), mp.cos(theta)
        return 2*s**(r-1)*c**(3-r)/mp.beta(a, b)

    def integrand(theta):
        s, c = mp.sin(theta), mp.cos(theta)
        return -mp.log(s)*(s**2/r-c**2/(4-r))*density(theta)

    domain = [0, mp.pi/4, mp.pi/2]
    assert abs(mp.quad(density, domain)-1) < mp.mpf("1e-32")
    coefficient = 2*mp.pi**2*mp.quad(integrand, domain)
    assert abs(coefficient+mp.pi**2/(2*r)) < mp.mpf("1e-32")
    print(r, mp.nstr(coefficient, 14))
