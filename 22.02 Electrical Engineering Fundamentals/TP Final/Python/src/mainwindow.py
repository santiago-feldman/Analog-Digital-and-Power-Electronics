# PyQt5 modules
from PyQt5.QtWidgets import QMainWindow

# Project modules
from src.ui.mainwindow import Ui_MainWindow
from src.package.calculator import Calculator


class MainWindow(QMainWindow, Ui_MainWindow):

    def __init__(self):
        super(MainWindow, self).__init__()
        self.setupUi(self)
        self.calculator = Calculator()

        # Values
        # First Order Filter Values
        # Bode Values
        self.fstF = 0
        self.fstGMax = 0
        self.fstGBand = 0
        self.fstFilter = "HIGH PASS"
        # System Exit Values
        self.fstEntryA = 0
        self.fstEntryF = 0
        self.fstEntryDC = 0
        self.fstEntry = 0
        # Second Order Filter Values
        # Bode Values
        self.sndF = 0
        self.sndE = 0
        self.sndGMax = 0
        self.sndGBand = 0
        self.sndFilter = "HIGH PASS"
        self.sndWnotch = 0
        self.sndEnotch = 0
        # System Exit Values
        self.sndEntryA = 0
        self.sndEntryF = 0
        self.sndEntryDC = 0
        self.sndEntry = ""
        # RLC Circuit Variables
        # Components Variables
        self.rlcR = 0
        self.rlcL = 0
        self.rlcC = 0
        self.rlcNod = 0
        self.rlcInv = 0
        # System Exit Values
        self.rlcEntryA = 0
        self.rlcEntryF = 0
        self.rlcEntryDC = 0
        self.rlcEntry = 0

        # Connections
        # First Order Filter Connections
        # Bode Connections
        self.fstFrequency.valueChanged.connect(self.fstSaveFrequency)
        self.fstGainType.currentIndexChanged.connect(self.fstEnableGainValue)
        self.fstGainType.currentIndexChanged.connect(self.fstEnableFilterType)
        self.fstGainType.currentIndexChanged.connect(self.fstClearGainValue)
        self.fstGainValue.valueChanged.connect(self.fstSaveGain)
        self.fstFilterType.currentIndexChanged.connect(self.fstSaveFilterType)
        self.fstFilterType.currentIndexChanged.connect(self.fstEnableBodeGraph)
        self.fstBodeGraph.clicked.connect(self.fstPlotBode)
        # System Exit Connections
        self.fstFilterType.currentIndexChanged.connect(self.fstEnableEntrySignal)
        self.fstEntrySignal.currentIndexChanged.connect(self.fstEnableEntryOptions)
        self.fstEntrySignal.currentIndexChanged.connect(self.fstEnableExitGraph)
        self.fstEntrySignal.currentIndexChanged.connect(self.fstClearExitOptions)
        self.fstEntryAmplitude.valueChanged.connect(self.fstSaveEntryAmplitude)
        self.fstEntryFrequency.valueChanged.connect(self.fstSaveEntryFrequency)
        self.fstEntryDutyCycle.valueChanged.connect(self.fstSaveEntryDutyCycle)
        self.fstExitGraph.clicked.connect(self.fstPlotExit)
        # Second Order Filter Connections
        # Bode Connections
        self.sndFrequency.valueChanged.connect(self.sndSaveFrequency)
        self.sndFrequency.valueChanged.connect(self.sndAdaptNotch)
        self.sndDampFactor.valueChanged.connect(self.sndSaveDampFactor)
        self.sndGainType.currentIndexChanged.connect(self.sndEnableGainValue)
        self.sndGainType.currentIndexChanged.connect(self.sndEnableFilterType)
        self.sndGainType.currentIndexChanged.connect(self.sndClearGainValue)
        self.sndGainValue.textChanged.connect(self.sndSaveGainValue)
        self.sndFilterType.currentIndexChanged.connect(self.sndSaveFilterType)
        self.sndFilterType.currentIndexChanged.connect(self.sndEnableBodeGraph)
        self.sndFilterType.currentIndexChanged.connect(self.sndEnableNotch)
        self.sndFilterType.currentIndexChanged.connect(self.sndClearNotch)
        self.sndFilterType.currentIndexChanged.connect(self.sndSetNotchCondition)
        self.sndNotchFrequency.valueChanged.connect(self.sndSaveNotchFrequency)
        self.sndNotchDampFactor.valueChanged.connect(self.sndSaveNotchDampFactor)
        self.sndBodeGraph.clicked.connect(self.sndPlotBode)
        # System Exit Connections
        self.sndFilterType.currentIndexChanged.connect(self.sndEnableEntrySignal)
        self.sndEntrySignal.currentIndexChanged.connect(self.sndEnableEntryOptions)
        self.sndEntrySignal.currentIndexChanged.connect(self.sndEnableExitGraph)
        self.sndEntrySignal.currentIndexChanged.connect(self.sndClearExitOptions)
        self.sndEntryAmplitude.valueChanged.connect(self.sndSaveEntryAmplitude)
        self.sndEntryFrequency.valueChanged.connect(self.sndSaveEntryFrequency)
        self.sndEntryDutyCycle.valueChanged.connect(self.sndSaveEntryDutyCycle)
        self.sndExitGraph.clicked.connect(self.sndPlotExit)
        # RLC Circuit Connections
        # Components Connections
        self.rlcResistance.valueChanged.connect(self.rlcSaveResistance)
        self.rlcInductance.valueChanged.connect(self.rlcSaveInductance)
        self.rlcCapacitance.valueChanged.connect(self.rlcSaveCapacitance)
        self.rlcNodes.currentIndexChanged.connect(self.rlcSaveNodes)
        self.rlcNodes.currentIndexChanged.connect(self.rlcEnableBodeGraph)
        self.rlcBodeGraph.clicked.connect(self.rlcPlotBode)
        # System Exit Connections
        self.rlcNodes.currentIndexChanged.connect(self.rlcEnableEntrySignal)
        self.rlcEntrySignal.currentIndexChanged.connect(self.rlcEnableEntryOptions)
        self.rlcEntrySignal.currentIndexChanged.connect(self.rlcEnableExitGraph)
        self.rlcEntrySignal.currentIndexChanged.connect(self.rlcClearExitOptions)
        self.rlcEntryAmplitude.valueChanged.connect(self.rlcSaveEntryAmplitude)
        self.rlcEntryFrequency.valueChanged.connect(self.rlcSaveEntryFrequency)
        self.rlcEntryDutyCycle.valueChanged.connect(self.rlcSaveEntryDutyCycle)
        self.rlcExitGraph.clicked.connect(self.rlcPlotExit)

    # Save Methods
    # First Order Filters Saves
    # Bode Saves
    def fstSaveFrequency(self, value):
        self.fstF = value

    def fstSaveGain(self, value):
        if self.fstGainType.currentIndex() == 1:
            self.fstGMax = value
            self.fstGBand = 0
        elif self.fstGainType.currentIndex() == 2:
            self.fstGBand = value
            self.fstGMax = 0

    def fstSaveFilterType(self, index):
        if index == 1:
            self.fstFilter = "HIGH_PASS"
        elif index == 2:
            self.fstFilter = "LOW_PASS"
        elif index == 3:
            self.fstFilter = "ALL_PASS"

    # System Exit Saves
    def fstSaveEntryAmplitude(self, value):
        self.fstEntryA = value

    def fstSaveEntryFrequency(self, value):
        self.fstEntryF = value

    def fstSaveEntryDutyCycle(self, value):
        self.fstEntryDC = value

    # Second Order Filters Saves
    # Bode Saves
    def sndSaveFrequency(self, value):
        self.sndF = value

    def sndSaveDampFactor(self, value):
        self.sndE = value

    def sndSaveGainValue(self, value):
        if self.sndGainType.currentIndex() == 1:
            self.sndGMax = value
            self.sndGBand = 0
        elif self.sndGainType.currentIndex() == 2:
            self.sndGBand = value
            self.sndGMax = 0

    def sndSaveFilterType(self, index):
        if index == 1:
            self.sndFilter = "HIGH_PASS"
        elif index == 2:
            self.sndFilter = "LOW_PASS"
        elif index == 3:
            self.sndFilter = "ALL_PASS"
        elif index == 4:
            self.sndFilter = "BAND_PASS"
        elif index == 5:
            self.sndFilter = "NOTCH"
        elif index == 6:
            self.sndFilter = "LOW_PASS_NOTCH"
        elif index == 7:
            self.sndFilter = "HIGH_PASS_NOTCH"

    def sndSaveNotchFrequency(self, value):
        self.sndWnotch = value

    def sndSaveNotchDampFactor(self, value):
        self.sndEnotch = value

    # System Exit Saves
    def rlcSaveEntryAmplitude(self, value):
        self.rlcEntryA = value

    def rlcSaveEntryFrequency(self, value):
        self.rlcEntryF = value

    def rlcSaveEntryDutyCycle(self, value):
        self.rlcEntryDC = value

    # RLC Circuit Saves
    # Components Saves
    def rlcSaveResistance(self, value):
        self.rlcR = value

    def rlcSaveInductance(self, value):
        self.rlcL = value

    def rlcSaveCapacitance(self, value):
        self.rlcC = value

    def rlcSaveNodes(self, index):
        if index == 1:
            self.rlcNod = "R"
        elif index == 2:
            self.rlcNod = "L"
        elif index == 3:
            self.rlcNod = "C"
        elif index == 4:
            self.rlcNod = "RC"
        elif index == 5:
            self.rlcNod = "RL"
        elif index == 6:
            self.rlcNod = "LC"

    # System Exit Saves
    def sndSaveEntryAmplitude(self, value):
        self.sndEntryA = value

    def sndSaveEntryFrequency(self, value):
        self.sndEntryF = value

    def sndSaveEntryDutyCycle(self, value):
        self.sndEntryDC = value

    # Enabling Methods
    # First Order Filters Enables
    # Bode Enables
    def fstEnableGainValue(self, index):
        if index != 0:
            self.fstGainValue.setEnabled(True)
        else:
            self.fstGainValue.setEnabled(False)

    def fstEnableFilterType(self, index):
        if index != 0:
            self.fstFilterType.setEnabled(True)

    def fstEnableBodeGraph(self, index):
        if index != 0:
            self.fstBodeGraph.setEnabled(True)

    # System Exit Enables
    def fstEnableEntrySignal(self, index):
        if index != 0:
            self.fstEntrySignal.setEnabled(True)

    def fstEnableEntryOptions(self, index):
        if index == 1:
            self.fstEntryAmplitude.setEnabled(True)
            self.fstEntryFrequency.setEnabled(True)
            self.fstEntryDutyCycle.setEnabled(False)
        elif index == 2:
            self.fstEntryAmplitude.setEnabled(True)
            self.fstEntryFrequency.setEnabled(False)
            self.fstEntryDutyCycle.setEnabled(False)
        elif index == 3:
            self.fstEntryAmplitude.setEnabled(True)
            self.fstEntryFrequency.setEnabled(True)
            self.fstEntryDutyCycle.setEnabled(True)
        else:
            self.fstEntryAmplitude.setEnabled(False)
            self.fstEntryFrequency.setEnabled(False)
            self.fstEntryDutyCycle.setEnabled(False)

    def fstEnableExitGraph(self, index):
        if index != 0:
            self.fstExitGraph.setEnabled(True)
        else:
            self.fstExitGraph.setEnabled(False)

    # Second Order Filters Enables
    # Bode Enables
    def sndEnableGainValue(self, index):
        if index != 0:
            self.sndGainValue.setEnabled(True)
        else:
            self.sndGainValue.setEnabled(False)

    def sndEnableFilterType(self, index):
        if index != 0:
            self.sndFilterType.setEnabled(True)

    def sndEnableBodeGraph(self, index):
        if index != 0:
            self.sndBodeGraph.setEnabled(True)

    def sndEnableNotch(self, index):
        if index >= 5:
            self.sndNotchFrequency.setEnabled(True)
            self.sndNotchDampFactor.setEnabled(True)
        else:
            self.sndNotchFrequency.setEnabled(False)
            self.sndNotchDampFactor.setEnabled(False)

    # System Exit Enables
    def sndEnableEntrySignal(self, index):
        if index != 0:
            self.sndEntrySignal.setEnabled(True)

    def sndEnableEntryOptions(self, index):
        if index == 1:
            self.sndEntryAmplitude.setEnabled(True)
            self.sndEntryFrequency.setEnabled(True)
            self.sndEntryDutyCycle.setEnabled(False)
        elif index == 2:
            self.sndEntryAmplitude.setEnabled(True)
            self.sndEntryFrequency.setEnabled(False)
            self.sndEntryDutyCycle.setEnabled(False)
        elif index == 3:
            self.sndEntryAmplitude.setEnabled(True)
            self.sndEntryFrequency.setEnabled(True)
            self.sndEntryDutyCycle.setEnabled(True)
        else:
            self.sndEntryAmplitude.setEnabled(False)
            self.sndEntryFrequency.setEnabled(False)
            self.sndEntryDutyCycle.setEnabled(False)

    def sndEnableExitGraph(self, index):
        if index != 0:
            self.sndExitGraph.setEnabled(True)
        else:
            self.sndExitGraph.setEnabled(False)

    # RLC Circuits Enables
    # Components Enables
    def rlcEnableBodeGraph(self, index):
        if index != 0:
            self.rlcBodeGraph.setEnabled(True)

    # System Exit Enables
    def rlcEnableEntrySignal(self, index):
        if index != 0:
            self.rlcEntrySignal.setEnabled(True)

    def rlcEnableEntryOptions(self, index):
        if index == 1:
            self.rlcEntryAmplitude.setEnabled(True)
            self.rlcEntryFrequency.setEnabled(True)
            self.rlcEntryDutyCycle.setEnabled(False)
        elif index == 2:
            self.rlcEntryAmplitude.setEnabled(True)
            self.rlcEntryFrequency.setEnabled(False)
            self.rlcEntryDutyCycle.setEnabled(False)
        elif index == 3:
            self.rlcEntryAmplitude.setEnabled(True)
            self.rlcEntryFrequency.setEnabled(True)
            self.rlcEntryDutyCycle.setEnabled(True)
        else:
            self.rlcEntryAmplitude.setEnabled(False)
            self.rlcEntryFrequency.setEnabled(False)
            self.rlcEntryDutyCycle.setEnabled(False)

    def rlcEnableExitGraph(self, index):
        if index != 0:
            self.rlcExitGraph.setEnabled(True)
        else:
            self.rlcExitGraph.setEnabled(False)

    # Clear Methods
    # First Order Filters Clears
    # Bode Clears
    def fstClearGainValue(self):
        self.fstGainValue.clear()

    # System Exit Clears
    def fstClearExitOptions(self):
        self.fstEntryAmplitude.clear()
        self.fstEntryFrequency.clear()
        self.fstEntryDutyCycle.clear()

    # Second Order Filters Clears
    # Bode Clears
    def sndClearGainValue(self):
        self.sndGainValue.clear()

    def sndClearNotch(self, index):
        if index < 5:
            self.sndNotchFrequency.clear()
            self.sndNotchDampFactor.clear()

    # System Exit Clears
    def sndClearExitOptions(self):
        self.sndEntryAmplitude.clear()
        self.sndEntryFrequency.clear()
        self.sndEntryDutyCycle.clear()

    # RLC Circuits Clears
    # System Exit Clears
    def rlcClearExitOptions(self):
        self.rlcEntryAmplitude.clear()
        self.rlcEntryFrequency.clear()
        self.rlcEntryDutyCycle.clear()

    # Plot Methods

    # Plot Methods
    # First Order Filters Plots
    # Bode Plots
    def fstPlotBode(self):
        if not self.fstErrorBode():
            self.calculator.firstOrderFilter(self.fstFilter, float(self.fstGMax), float(self.fstGBand),
                                             float(self.fstF))
            w, g, ph = self.calculator.getBode()

            self.fstMagnitudeBodePlot.canvas.ax.clear()
            self.fstMagnitudeBodePlot.canvas.ax.plot(w, g)
            self.fstMagnitudeBodePlot.canvas.ax.grid()
            self.fstMagnitudeBodePlot.canvas.ax.set_xlabel("Frecuencia [Hz]")
            self.fstMagnitudeBodePlot.canvas.ax.set_ylabel("Magnitud [dB]")
            self.fstMagnitudeBodePlot.canvas.ax.set_xscale('log')
            self.fstMagnitudeBodePlot.canvas.draw()

            self.fstPhaseBodePlot.canvas.ax.clear()
            self.fstPhaseBodePlot.canvas.ax.plot(w, ph)
            self.fstPhaseBodePlot.canvas.ax.grid()
            self.fstPhaseBodePlot.canvas.ax.set_xlabel("Frecuencia [Hz]")
            self.fstPhaseBodePlot.canvas.ax.set_ylabel("Fase [°]")
            self.fstPhaseBodePlot.canvas.ax.set_xscale('log')
            self.fstPhaseBodePlot.canvas.draw()

            pr, pi = self.calculator.getPoles()
            zr, zi = self.calculator.getZeros()

            self.fstPolesZerosPlot.canvas.ax.clear()
            self.fstPolesZerosPlot.canvas.ax.plot(pr, pi, 'xr')
            self.fstPolesZerosPlot.canvas.ax.plot(zr, zi, 'ob')
            self.fstPolesZerosPlot.canvas.ax.legend(['Zeros', 'Poles'], loc=2)
            self.fstPolesZerosPlot.canvas.ax.set_xlabel("Real")
            self.fstPolesZerosPlot.canvas.ax.set_ylabel("Imaginario")
            self.fstPolesZerosPlot.canvas.ax.grid()
            self.fstPolesZerosPlot.canvas.draw()

    # System Exit Plots
    def fstPlotExit(self):
        self.calculator.firstOrderFilter(self.fstFilter, float(self.fstGMax), float(self.fstGBand), float(self.fstF))
        if self.fstEntrySignal.currentIndex() == 1:
            self.fstPlotSine()
        elif self.fstEntrySignal.currentIndex() == 2:
            self.fstPlotPulse()
        elif self.fstEntrySignal.currentIndex() == 3:
            self.fstPlotPulseTrain()

    def fstPlotSine(self):
        if not self.fstErrorSine():
            x, [t, y, output] = self.calculator.getResponseToSine(self.fstEntryF, self.fstEntryA)

            self.fstExitPlot.canvas.ax.clear()
            self.fstExitPlot.canvas.ax.plot(t, x, 'r', label='Senoidal de entrada')
            self.fstExitPlot.canvas.ax.plot(t, y, 'b', label='Respuesta')
            self.fstExitPlot.canvas.ax.grid()
            self.fstExitPlot.canvas.ax.set_xlabel("Tiempo [s]")
            self.fstExitPlot.canvas.ax.legend(loc='upper right')
            self.fstExitPlot.canvas.draw()

    def fstPlotPulse(self):
        if not self.fstErrorPulse():
            x, [t, y, output] = self.calculator.getResponseToHeaviside(self.fstEntryA)

            self.fstExitPlot.canvas.ax.clear()
            self.fstExitPlot.canvas.ax.plot(t, x, 'r', label='Escalón de entrada')
            self.fstExitPlot.canvas.ax.plot(t, y, 'b', label='Respuesta')
            self.fstExitPlot.canvas.ax.grid()
            self.fstExitPlot.canvas.ax.set_xlabel("Tiempo [s]")
            self.fstExitPlot.canvas.ax.legend(loc='upper right')
            self.fstExitPlot.canvas.draw()

    def fstPlotPulseTrain(self):
        if not self.fstErrorPulse():
            x, [t, y, output] = self.calculator.getResponseToPulseTrain(self.fstEntryF, self.fstEntryA, self.fstEntryDC)

            self.fstExitPlot.canvas.ax.clear()
            self.fstExitPlot.canvas.ax.plot(t, x, 'r', label='Tren de pulsos')
            self.fstExitPlot.canvas.ax.plot(t, y, 'b', label='Respuesta')
            self.fstExitPlot.canvas.ax.grid()
            self.fstExitPlot.canvas.ax.set_xlabel("Tiempo [s]")
            self.fstExitPlot.canvas.ax.legend(loc='upper right')
            self.fstExitPlot.canvas.draw()

    # Second Order Filters Plots
    # Bode Plots
    def sndPlotBode(self):
        if not self.sndErrorBode():
            self.calculator.secondOrderFilter(self.sndFilter, float(self.sndGMax), float(self.sndGBand),
                                              float(self.sndF), float(self.sndE), float(self.sndWnotch),
                                              float(self.sndEnotch))
            w, g, ph = self.calculator.getBode()

            self.sndMagnitudeBodePlot.canvas.ax.clear()
            self.sndMagnitudeBodePlot.canvas.ax.plot(w, g)
            self.sndMagnitudeBodePlot.canvas.ax.grid()
            self.sndMagnitudeBodePlot.canvas.ax.set_xlabel("Frecuencia [Hz]")
            self.sndMagnitudeBodePlot.canvas.ax.set_ylabel("Magnitud [dB]")
            self.sndMagnitudeBodePlot.canvas.ax.set_xscale('log')
            self.sndMagnitudeBodePlot.canvas.draw()

            self.sndPhaseBodePlot.canvas.ax.clear()
            self.sndPhaseBodePlot.canvas.ax.plot(w, ph)
            self.sndPhaseBodePlot.canvas.ax.grid()
            self.sndPhaseBodePlot.canvas.ax.set_xlabel("Frecuencia [Hz]")
            self.sndPhaseBodePlot.canvas.ax.set_ylabel("Fase [°]")
            self.sndPhaseBodePlot.canvas.ax.set_xscale('log')
            self.sndPhaseBodePlot.canvas.draw()

            pr, pi = self.calculator.getPoles()
            zr, zi = self.calculator.getZeros()

            self.sndPolesZerosPlot.canvas.ax.clear()
            self.sndPolesZerosPlot.canvas.ax.plot(pr, pi, 'xr')
            self.sndPolesZerosPlot.canvas.ax.plot(zr, zi, 'ob')
            self.sndPolesZerosPlot.canvas.ax.legend(['Zeros', 'Poles'], loc=2)
            self.sndPolesZerosPlot.canvas.ax.set_xlabel("Real")
            self.sndPolesZerosPlot.canvas.ax.set_ylabel("Imaginario")
            self.sndPolesZerosPlot.canvas.ax.grid()
            self.sndPolesZerosPlot.canvas.draw()

    # System Exit Plots
    def sndPlotExit(self):
        self.calculator.secondOrderFilter(self.fstFilter, float(self.sndGMax), float(self.sndGBand), float(self.sndF),
                                          float(self.sndE), float(self.sndWnotch), float(self.sndEnotch))
        if self.sndEntrySignal.currentIndex() == 1:
            self.sndPlotSine()
        elif self.sndEntrySignal.currentIndex() == 2:
            self.sndPlotPulse()
        elif self.sndEntrySignal.currentIndex() == 3:
            self.sndPlotPulseTrain()

    def sndPlotSine(self):
        if not self.sndErrorSine():
            x, [t, y, output] = self.calculator.getResponseToSine(self.sndEntryF, self.sndEntryA)

            self.sndExitPlot.canvas.ax.clear()
            self.sndExitPlot.canvas.ax.plot(t, x, 'r', label='Senoidal de entrada')
            self.sndExitPlot.canvas.ax.plot(t, y, 'b', label='Respuesta')
            self.sndExitPlot.canvas.ax.grid()
            self.sndExitPlot.canvas.ax.set_xlabel("Tiempo [s]")
            self.sndExitPlot.canvas.ax.legend(loc='upper right')
            self.sndExitPlot.canvas.draw()

    def sndPlotPulse(self):
        if not self.sndErrorPulse():
            x, [t, y, output] = self.calculator.getResponseToHeaviside(self.sndEntryA)

            self.sndExitPlot.canvas.ax.clear()
            self.sndExitPlot.canvas.ax.plot(t, x, 'r', label='Escalón de entrada')
            self.sndExitPlot.canvas.ax.plot(t, y, 'b', label='Respuesta')
            self.sndExitPlot.canvas.ax.grid()
            self.sndExitPlot.canvas.ax.set_xlabel("Tiempo [s]")
            self.sndExitPlot.canvas.ax.legend(loc='upper right')
            self.sndExitPlot.canvas.draw()

    def sndPlotPulseTrain(self):
        if not self.sndErrorPulse():
            x, [t, y, output] = self.calculator.getResponseToPulseTrain(self.sndEntryF, self.sndEntryA, self.sndEntryDC)

            self.sndExitPlot.canvas.ax.clear()
            self.sndExitPlot.canvas.ax.plot(t, x, 'r', label='Tren de pulsos')
            self.sndExitPlot.canvas.ax.plot(t, y, 'b', label='Respuesta')
            self.sndExitPlot.canvas.ax.grid()
            self.sndExitPlot.canvas.ax.set_xlabel("Tiempo [s]")
            self.sndExitPlot.canvas.ax.legend(loc='upper right')
            self.sndExitPlot.canvas.draw()

    # RLC Circuits Plots
    # Bode Plots
    def rlcPlotBode(self):
        self.calculator.rlcCircuits(self.rlcNod, self.rlcR, self.rlcL, self.rlcC)
        w, g, ph = self.calculator.getBode()

        self.rlcMagnitudeBodePlot.canvas.ax.clear()
        self.rlcMagnitudeBodePlot.canvas.ax.plot(w, g)
        self.rlcMagnitudeBodePlot.canvas.ax.grid()
        self.rlcMagnitudeBodePlot.canvas.ax.set_xlabel("Frecuencia [Hz]")
        self.rlcMagnitudeBodePlot.canvas.ax.set_ylabel("Magnitud [dB]")
        self.rlcMagnitudeBodePlot.canvas.ax.set_xscale('log')
        self.rlcMagnitudeBodePlot.canvas.draw()

        self.rlcPhaseBodePlot.canvas.ax.clear()
        self.rlcPhaseBodePlot.canvas.ax.plot(w, ph)
        self.rlcPhaseBodePlot.canvas.ax.grid()
        self.rlcPhaseBodePlot.canvas.ax.set_xlabel("Frecuencia [Hz]")
        self.rlcPhaseBodePlot.canvas.ax.set_ylabel("Fase [°]")
        self.rlcPhaseBodePlot.canvas.ax.set_xscale('log')
        self.rlcPhaseBodePlot.canvas.draw()

    # System Exit Plots
    def rlcPlotExit(self):
        self.calculator.rlcCircuits(self.rlcNod, self.rlcR, self.rlcL, self.rlcC)
        if self.rlcEntrySignal.currentIndex() == 1:
            self.rlcPlotSine()
        elif self.rlcEntrySignal.currentIndex() == 2:
            self.rlcPlotPulse()
        elif self.rlcEntrySignal.currentIndex() == 3:
            self.rlcPlotPulseTrain()

    def rlcPlotSine(self):
        if not self.rlcErrorSine():
            x, [t, y, output] = self.calculator.getResponseToSine(self.rlcEntryF, self.rlcEntryA)

            self.rlcExitPlot.canvas.ax.clear()
            self.rlcExitPlot.canvas.ax.plot(t, x, 'r', label='Senoidal de entrada')
            self.rlcExitPlot.canvas.ax.plot(t, y, 'b', label='Respuesta')
            self.rlcExitPlot.canvas.ax.grid()
            self.rlcExitPlot.canvas.ax.set_xlabel("Tiempo [s]")
            self.rlcExitPlot.canvas.ax.legend(loc='upper right')
            self.rlcExitPlot.canvas.draw()

    def rlcPlotPulse(self):
        if not self.rlcErrorPulse():
            x, [t, y, output] = self.calculator.getResponseToHeaviside(self.rlcEntryA)

            self.rlcExitPlot.canvas.ax.clear()
            self.rlcExitPlot.canvas.ax.plot(t, x, 'r', label='Escalón de entrada')
            self.rlcExitPlot.canvas.ax.plot(t, y, 'b', label='Respuesta')
            self.rlcExitPlot.canvas.ax.grid()
            self.rlcExitPlot.canvas.ax.set_xlabel("Tiempo [s]")
            self.rlcExitPlot.canvas.ax.legend(loc='upper right')
            self.rlcExitPlot.canvas.draw()

    def rlcPlotPulseTrain(self):
        if not self.rlcErrorPulse():
            x, [t, y, output] = self.calculator.getResponseToPulseTrain(self.rlcEntryF, self.rlcEntryA, self.rlcEntryDC)

            self.rlcExitPlot.canvas.ax.clear()
            self.rlcExitPlot.canvas.ax.plot(t, x, 'r', label='Tren de pulsos')
            self.rlcExitPlot.canvas.ax.plot(t, y, 'b', label='Respuesta')
            self.rlcExitPlot.canvas.ax.grid()
            self.rlcExitPlot.canvas.ax.set_xlabel("Tiempo [s]")
            self.rlcExitPlot.canvas.ax.legend(loc='upper right')
            self.rlcExitPlot.canvas.draw()

    # Error Management
    # First Order Filters Errors
    # Bode Errors
    def fstErrorBode(self):
        if self.fstF == 0:
            self.fstErrorBodeMsg.setText("La frecuencia no puede ser nula.")
            return True
        elif self.fstGMax == 0 and self.fstGBand == 0:
            self.fstErrorBodeMsg.setText("La ganancia no puede ser nula.")
            return True
        else:
            self.fstErrorBodeMsg.clear()
            return False

    # System Exit Errors
    def fstErrorSine(self):
        if self.fstEntryA == 0:
            self.fstErrorExitMsg.setText("La amplitud no puede ser nula.")
            return True
        elif self.fstEntryF == 0:
            self.fstErrorExitMsg.setText("La frecuencia no puede ser nula.")
            return True
        else:
            self.fstErrorExitMsg.clear()
            return False

    def fstErrorPulse(self):
        if self.fstEntryA == 0:
            self.fstErrorExitMsg.setText("La amplitud no puede ser nula.")
            return True
        else:
            self.fstErrorExitMsg.clear()
            return False

    def fstErrorPulseTrain(self):
        if self.fstEntryA == 0:
            self.fstErrorExitMsg.setText("La amplitud no puede ser nula.")
            return True
        elif self.fstEntryF == 0:
            self.fstErrorExitMsg.setText("La frecuencia no puede ser nula.")
            return True
        elif self.fstEntryDC <= 0 or self.fstEntryDC >= 1:
            self.fstErrorExitMsg.setText("El Duty Cycle debe estar entre 0 y 1.")
            return True
        else:
            self.fstErrorExitMsg.clear()
            return False

    # Second Order Filters Errors
    # Bode Errors
    def sndErrorBode(self):
        if self.sndF == 0:
            self.sndErrorBodeMsg.setText("La frecuencia no puede ser nula.")
            return True
        elif self.sndE == 0:
            self.sndErrorBodeMsg.setText("El factor de amortiguamiento no puede ser nulo.")
            return True
        elif self.sndGMax == 0 and self.sndGBand == 0:
            self.sndErrorBodeMsg.setText("La ganancia no puede ser nula.")
            return True
        # elif self.sndFilterType.currentIndex() >= 6:
        #     if self.sndWnotch == 0:
        #         self.sndErrorBodeMsg.setText("La frecuencia del Notch no puede ser nula.")
        #         return True
        #     elif self.sndEnotch == 0:
        #         self.sndErrorBodeMsg.setText("El amortiguamiento del Notch no puede ser nulo.")
        #         return True
        else:
            self.sndErrorBodeMsg.clear()
            return False

    def sndSetNotchCondition(self, index):
        if index == 6:
            self.sndNotchFrequency.setMinimum(self.sndF)
        elif index == 7:
            self.sndNotchFrequency.setMaximum(self.sndF)

    def sndAdaptNotch(self, value):
        if self.sndFilterType.currentIndex() == 6:
            self.sndNotchFrequency.setMinimum(value)
        elif self.sndFilterType.currentIndex() == 7:
            self.sndNotchFrequency.setMaximum(value)

    # System Exit Errors
    def sndErrorSine(self):
        if self.sndEntryA == 0:
            self.sndErrorExitMsg.setText("La amplitud no puede ser nula.")
            return True
        elif self.sndEntryF == 0:
            self.sndErrorExitMsg.setText("La frecuencia no puede ser nula.")
            return True
        else:
            self.sndErrorExitMsg.clear()
            return False

    def sndErrorPulse(self):
        if self.sndEntryA == 0:
            self.sndErrorExitMsg.setText("La amplitud no puede ser nula.")
            return True
        else:
            self.sndErrorExitMsg.clear()
            return False

    def sndErrorPulseTrain(self):
        if self.sndEntryA == 0:
            self.sndErrorExitMsg.setText("La amplitud no puede ser nula.")
            return True
        elif self.sndEntryF == 0:
            self.sndErrorExitMsg.setText("La frecuencia no puede ser nula.")
            return True
        elif self.sndEntryDC <= 0 or self.sndEntryDC >= 1:
            self.sndErrorExitMsg.setText("El Duty Cycle debe estar entre 0 y 1.")
            return True
        else:
            self.sndErrorExitMsg.clear()
            return False

    # RLC Circuits Errors
    # System Exit Errors
    def rlcErrorSine(self):
        if self.rlcEntryA == 0:
            self.rlcErrorExitMsg.setText("La amplitud no puede ser nula.")
            return True
        elif self.rlcEntryF == 0:
            self.rlcErrorExitMsg.setText("La frecuencia no puede ser nula.")
            return True
        else:
            self.rlcErrorExitMsg.clear()
            return False

    def rlcErrorPulse(self):
        if self.rlcEntryA == 0:
            self.rlcErrorExitMsg.setText("La amplitud no puede ser nula.")
            return True
        else:
            self.rlcErrorExitMsg.clear()
            return False

    def rlcErrorPulseTrain(self):
        if self.rlcEntryA == 0:
            self.rlcErrorExitMsg.setText("La amplitud no puede ser nula.")
            return True
        elif self.rlcEntryF == 0:
            self.rlcErrorExitMsg.setText("La frecuencia no puede ser nula.")
            return True
        elif self.rlcEntryDC <= 0 or self.fstEntryDC >= 1:
            self.rlcErrorExitMsg.setText("El Duty Cycle debe estar entre 0 y 1.")
            return True
        else:
            self.rlcErrorExitMsg.clear()
            return False
