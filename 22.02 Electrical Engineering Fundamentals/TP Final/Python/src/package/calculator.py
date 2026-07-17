from scipy import signal
from sympy.solvers import solve
from sympy import Symbol
import numpy


class Calculator:

    def __init__(self):
        self.sys = 0
        self.wp = 0

    # Filter Management
    def firstOrderFilter(self, filterType, maxG, bandG, wp):
        wp *= (2 * numpy.pi)
        self.wp = wp
        if filterType == 'HIGH_PASS':
            self.fstOrderHighPass(maxG, bandG, wp)
            return True
        elif filterType == 'LOW_PASS':
            self.fstOrderLowPass(maxG, bandG, wp)
            return True
        elif filterType == 'ALL_PASS':
            self.fstOrderAllPass(maxG, bandG, wp)
            return True
        else:
            return False

    def secondOrderFilter(self, filterType, maxG, bandG, wp, E, wz, Ez):
        wp *= (2 * numpy.pi)
        wz *= (2 * numpy.pi)
        self.wp = wp
        if filterType == 'HIGH_PASS':
            self.sndOrderHighPass(maxG, bandG, wp, E)
            return True
        elif filterType == 'LOW_PASS':
            self.sndOrderLowPass(maxG, bandG, wp, E)
            return True
        elif filterType == 'ALL_PASS':
            self.sndOrderAllPass(maxG, bandG, wp, E)
            return True
        elif filterType == 'BAND_PASS':
            self.sndOrderBandPass(maxG, bandG, wp, E)
            return True
        elif filterType == 'NOTCH':
            self.sndOrderNotch(maxG, bandG, wp, E)
            return True
        elif filterType == 'LOW_PASS_NOTCH':
            if wz > wp:
                self.sndOrderLowPassNotch(maxG, bandG, wp, E, wz, Ez)
                return True
            else:
                return False
        elif filterType == 'HIGH_PASS_NOTCH':
            if wz < wp:
                self.sndOrderHighPassNotch(maxG, bandG, wp, E, wz, Ez)
                return True
            else:
                return False
        else:
            return False

    # Filters Calculations
    # First Order Filters Calculations
    def fstOrderLowPass(self, maxG, bandG, wp):
        # H(s) = K/((s/wp)+1)
        if maxG != 0 and maxG != '':
            K = maxG
        else:
            K = bandG

        self.sys = signal.lti([K], [1 / wp, 1])

    def fstOrderHighPass(self, maxG, bandG, wp):
        # H(s) = K*s/((s/wp)+1)
        if maxG != 0 and maxG != '':
            K = maxG / wp
        else:
            K = bandG / wp

        self.sys = signal.lti([K, 0], [1 / wp, 1])

    def fstOrderAllPass(self, maxG, bandG, wp):
        # H(s) = K*((s/wp)-1)/((s/wp)+1)
        if maxG != 0 and maxG != '':
            K = maxG
        else:
            K = bandG

        self.sys = signal.lti([K / wp, -K], [1 / wp, 1])

    # Second Order Filters Calculations
    def sndOrderLowPass(self, maxG, bandG, wp, E):
        # H(s) = K/((s/wp)^2+2(E/wp)*s+1)
        Q = 1 / (2 * E)
        rootOfB = (wp ** 2 * numpy.sqrt(1 - 1 / (4 * Q ** 2))) / Q
        if maxG != 0 and maxG != '':
            if numpy.isnan(rootOfB):
                K = maxG
            else:
                a0 = Symbol('a0', positive=True)
                K = float(solve(a0 * wp ** 2 / rootOfB - maxG, a0)[0])
        else:
            K = bandG

        self.sys = signal.lti([K], [(1 / wp) ** 2, 2 * (E / wp), 1])

    def sndOrderHighPass(self, maxG, bandG, wp, E):
        # H(s) = K*s^2/((s/wp)^2+2(E/wp)*s+1)
        Q = 1 / (2 * E)
        rootOfB = (numpy.sqrt(1 - 1 / (4 * Q ** 2))) / Q
        if maxG != 0 and maxG != '':
            if numpy.isnan(rootOfB):
                K = maxG / (wp ** 2)
            else:
                a0 = Symbol('a0', positive=True)
                K = float(solve(a0 * wp ** 2 / rootOfB - maxG, a0)[0])
        else:
            K = bandG / (wp ** 2)

        self.sys = signal.lti([K, 0, 0], [(1 / wp) ** 2, 2 * (E / wp), 1])

    def sndOrderAllPass(self, maxG, bandG, wp, E):
        # H(s) = K*((s/wp)^2-2(E/wp)*s+1)/((s/wp)^2+2(E/wp)*s+1)
        if maxG != 0 and maxG != '':
            K = maxG
        else:
            K = bandG

        self.sys = signal.lti([K * ((1 / wp) ** 2), -K * 2 * (E / wp), K], [(1 / wp) ** 2, 2 * (E / wp), 1])

    def sndOrderBandPass(self, maxG, bandG, w0, E):
        # H(s) = K*s/((s/wp)^2+2(E/wp)*s+1)
        Q = 1 / (2 * E)
        rootOfB = w0 / Q
        if maxG != 0 and maxG != '':
            if numpy.isnan(rootOfB):
                K = 2 * E * maxG / w0
            else:
                a0 = Symbol('a0', positive=True)
                K = float(solve(a0 * w0 ** 2 / rootOfB - maxG, a0)[0])
        else:
            K = 2 * E * bandG / w0

        self.sys = signal.lti([K, 0], [(1 / w0) ** 2, 2 * (E / w0), 1])

    def sndOrderNotch(self, maxG, bandG, wp, E):
        # H(s) = K*((s/wp)^2+1)/((s/wp)^2+2(E/wp)*s+1)
        if maxG != 0 and maxG != '':
            K = maxG
        else:
            K = bandG

        self.sys = signal.lti([K * ((1 / wp) ** 2), 0, K], [(1 / wp) ** 2, 2 * (E / wp), 1])

    def sndOrderLowPassNotch(self, maxG, bandG, wp, E, wz, Ez):
        # H(s) = K*((s/wz)^2+2(Ez/wz)*s+1)/((s/wp)^2+2(E/wp)*s+1)
        Q = 1 / (2 * E)
        badassSquareRoot = numpy.sqrt(
            ((1 - (wz / wp) ** 2) ** 2 + (1 / (Q ** 2)) * (wz / wp) ** 2) / (1 - (1 / (4 * Q ** 2))))
        if maxG != 0 and maxG != '':
            if numpy.isnan(badassSquareRoot):
                K = maxG
            else:
                a0 = Symbol('a0', positive=True)
                K = float(solve(a0 * wp ** 2 * Q * badassSquareRoot - maxG, a0)[0])
        else:
            K = bandG

        self.sys = signal.lti([K * ((1 / wz) ** 2), K * 2 * (Ez / wz), K], [(1 / wp) ** 2, 2 * (E / wp), 1])

    def sndOrderHighPassNotch(self, maxG, bandG, wp, E, wz, Ez):
        # H(s) = K*((s/wz)^2+2(Ez/wz)*s+1)/((s/wp)^2+2(E/wp)*s+1)
        Q = 1 / (2 * E)
        badassSquareRoot = numpy.sqrt(
            ((1 - (wz / wp) ** 2) ** 2 + (1 / (Q ** 2)) * (wz / wp) ** 2) / (1 - (1 / (4 * Q ** 2))))
        if maxG != 0 and maxG != '':
            if numpy.isnan(badassSquareRoot):
                K = maxG * (wz / wp) ** 2
            else:
                a0 = Symbol('a0', positive=True)
                K = float(solve(a0 * wp ** 2 * Q * badassSquareRoot - maxG, a0)[0])
        else:
            K = bandG * (wz / wp) ** 2

        self.sys = signal.lti([K * ((1 / wz) ** 2), K * 2 * (Ez / wz), K], [(1 / wp) ** 2, 2 * (E / wp), 1])

    # Circuit Calculations
    def rlcCircuits(self, nodes, R, L, C):
        a = 0
        b = 0
        c = 0
        if nodes == 'R':
            # H(s) = RCs/(LCs^2+RCs+1)
            b = R * C
        elif nodes == 'L':
            # H(s) = LCs^2/(LCs^2+RCs+1)
            a = L * C
        elif nodes == 'C':
            # H(s) = 1/(LCs^2+RCs+1)
            c = 1
        elif nodes == 'RL':
            # H(s) = (LCs^2+RCs)/(LCs^2+RCs+1)
            a = L * C
            b = R * C
        elif nodes == 'RC':
            # H(s) = (RCs+1)/(LCs^2+RCs+1)
            b = R * C
            c = 1
        elif nodes == 'LC':
            # H(s) = (LCs^2+1)/(LCs^2+RCs+1)
            a = L * C
            c = 1
        self.sys = signal.lti([a, b, c], [L * C, R * C, 1])

    # Plot Calculations
    def getBode(self):
        w, g, phase = self.sys.bode()
        w = w / (2 * numpy.pi)

        return w, g, phase

    def getResponseToSine(self, f, A):
        t = numpy.linspace(0, 10 * (1 / f), 13000)
        x = A * numpy.sin(2 * numpy.pi * f * t)

        return x, self.sys.output(x, t)

    def getResponseToHeaviside(self, A):
        if self.wp == 0:
            self.wp = 0.1

        t = numpy.linspace((1 / self.wp), 5 * (1 / self.wp), 5000)
        x = A * (numpy.sign(t))

        return x, self.sys.output(x, t)

    def getResponseToPulseTrain(self, f, A, dc):
        t = numpy.linspace((1 / f), 10 * (1 / f), 5000)
        x = A * signal.square(2 * numpy.pi * f * t, dc)

        return x, self.sys.output(x, t)

    def getPoles(self):
        return numpy.real(self.sys.poles), numpy.imag(self.sys.poles)

    def getZeros(self):
        return numpy.real(self.sys.zeros), numpy.imag(self.sys.zeros)
