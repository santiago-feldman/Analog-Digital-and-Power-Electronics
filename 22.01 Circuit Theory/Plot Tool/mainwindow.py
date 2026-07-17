from GUI_TP1_TC import *
import numpy as np
import os
from PyQt5.QtWidgets import QFileDialog, QMessageBox, QInputDialog
import PyQt5.QtWidgets

import scipy.signal as signal
from numpy import logspace, log10, floor, pi

from matplotlib.figure import Figure
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.backends.backend_qt5agg import NavigationToolbar2QT as NavigationToolbar

from myFunction import myFunction
import Parsers as parser
from PyQt5 import QtGui, QtWidgets

class MainWindow(QtWidgets.QMainWindow, Ui_MainWindow):
    def __init__(self, *args, **kwargs):
        QtWidgets.QMainWindow.__init__(self, *args, **kwargs)
        self.setupUi(self)

        self.setWindowTitle("Plot Tool - Grupo 1")
        
    ###Funciones
        self.functionList = [myFunction(), myFunction(), myFunction(), myFunction(), myFunction()]

    ###Importados
        #Variables
        self.selectedImportFunction = 0

        #Botones
        self.ltspice_button.clicked.connect(self.importSpice)
        self.csv_button.clicked.connect(self.importCSV)
        self.funcion1_datos.clicked.connect(lambda: self.selectDataFunction(0))
        self.funcion2_datos.clicked.connect(lambda: self.selectDataFunction(1))
        self.funcion3_datos.clicked.connect(lambda: self.selectDataFunction(2))
        self.funcion4_datos.clicked.connect(lambda: self.selectDataFunction(3))
        self.funcion5_datos.clicked.connect(lambda: self.selectDataFunction(4))

    ###Funcion Transferencia
        #Variables
        self.selectedTransferFunction = 0
        self.numerator = [0.0]
        self.denominator = [0.0]
        self.updateEquationLabel()

        #Validacion de coeficientes
        regexVal = QtGui.QRegExpValidator(QtCore.QRegExp("((\+|-)?\d+\.?\d*((e|E)(\+|-)?\d+)?($|,(?!$)))+"))
        self.numer_edit.setValidator(regexVal)
        self.denom_edit.setValidator(regexVal)

        #Botones
        self.agregartf_button.clicked.connect(self.acceptTF)
        self.borrartf_button.clicked.connect(self.eraseTF)
        self.funcion1_tf.clicked.connect(lambda: self.selectTransferFunction(0))
        self.funcion2_tf.clicked.connect(lambda: self.selectTransferFunction(1))
        self.funcion3_tf.clicked.connect(lambda: self.selectTransferFunction(2))
        self.funcion4_tf.clicked.connect(lambda: self.selectTransferFunction(3))
        self.funcion5_tf.clicked.connect(lambda: self.selectTransferFunction(4))
        self.funcion1_tf.setChecked(True)

    ###Visualizacion
        #Variables
        self.viewFunctions = (False, False, False, False, False)

        #Botones
        self.actualizarvisual_button.clicked.connect(self.updatePlots)
        self.hz_button.toggled.connect(self.isHzorRads)
        self.rads_button.toggled.connect(self.isHzorRads)
        self.grillacompleta_button.toggled.connect(self.updatePlots)
        self.grillasimple_button.toggled.connect(self.updatePlots)
        self.grillavacia_button.toggled.connect(self.updatePlots)
        self.logaritmic_button.toggled.connect(self.updatePlots)
        self.lineal_button.toggled.connect(self.updatePlots)
        self.seeg1_button.stateChanged.connect(self.seePlots)
        self.seeg2_button.stateChanged.connect(self.seePlots)

    ###Entradas
        #Botones
        self.actualizarentrada_button.clicked.connect(self.updatePlots)
        self.plots_tabs.currentChanged.connect(self.tabChanged)

        #Validacion
        self.freq_edit.setValidator(QtGui.QDoubleValidator(1e-16, 1e16, 8, self))
        self.amp_edit.setValidator(QtGui.QDoubleValidator(-10000, 10000, 8, self))
        self.duty_edit.setValidator(QtGui.QDoubleValidator(1e-16, 1, 8, self))

    ###Configuraciones de los graficos
        self.minx1_edit.setValidator(QtGui.QDoubleValidator(-1e16, 1e16, 8, self))
        self.maxx1_edit.setValidator(QtGui.QDoubleValidator(-1e16, 1e16, 8, self))
        self.miny1_edit.setValidator(QtGui.QDoubleValidator(-1e16, 1e16, 8, self))
        self.maxy1_edit.setValidator(QtGui.QDoubleValidator(-1e16, 1e16, 8, self))
        self.minx2_edit.setValidator(QtGui.QDoubleValidator(-1e16, 1e16, 8, self))
        self.maxx2_edit.setValidator(QtGui.QDoubleValidator(-1e16, 1e16, 8, self))
        self.miny2_edit.setValidator(QtGui.QDoubleValidator(-1e16, 1e16, 8, self))
        self.maxy2_edit.setValidator(QtGui.QDoubleValidator(-1e16, 1e16, 8, self))
        self.actualizargrafs_button.clicked.connect(self.updatePlots)

        #Grafico Bode Amplitud
        self.figure_amp = Figure()
        self.canvas_amp = FigureCanvas(self.figure_amp)
        self.axes_amp = self.figure_amp.subplots()
        self.bodeamplitud_layout.addWidget(NavigationToolbar(self.canvas_amp, self))
        self.bodeamplitud_layout.addWidget(self.canvas_amp)
        self.axes_amp.set_xscale('log')

        #Grafico Bode Fase
        self.figure_fase = Figure()
        self.canvas_fase = FigureCanvas(self.figure_fase)
        self.axes_fase = self.figure_fase.subplots()
        self.bodefase_layout.addWidget(NavigationToolbar(self.canvas_fase, self))
        self.bodefase_layout.addWidget(self.canvas_fase)
        self.axes_fase.set_xscale('log')

        #Grafico Polos y Ceros
        self.figure_pz = Figure()
        self.canvas_pz = FigureCanvas(self.figure_pz)
        self.axes_pz = self.figure_pz.subplots()
        self.polosyceros_layout.addWidget(NavigationToolbar(self.canvas_pz, self))
        self.polosyceros_layout.addWidget(self.canvas_pz)

        #Grafico Respuesta Temporal
        self.figure_temp = Figure()
        self.canvas_temp = FigureCanvas(self.figure_temp)
        self.axes_temp = self.figure_temp.subplots()
        self.rtatemporal_layout.addWidget(NavigationToolbar(self.canvas_temp, self))
        self.rtatemporal_layout.addWidget(self.canvas_temp)

        self.updateEquationLabel()
        self.updateEquationList()
        self.updatePlots()

    ###Funciones

    ###Importar
    def importSpice(self):
        filepath = QFileDialog.getOpenFileName(self, 'Open file', 'c:\\', "Text files (*.txt)")[0]
        if os.path.exists(filepath):
            try:
                type, var1, var2, var3 = parser.spice_parser(filepath)
                name = QInputDialog.getText(self, 'Importar mediciones', 'Nombre de la función:')[0]
                if(type == "Freq."):
                    self.functionList[self.selectedImportFunction].setParsedTF(var1, var2, var3, "Spice", name)
                elif(type == "time"):
                    self.functionList[self.selectedImportFunction].setParsedTemporal(var1, var2, "Spice", name)

                self.updateEquationList()
                self.funcion1_visual.setChecked(True if self.funcion1_datos.isChecked() else self.funcion1_datos.isChecked())
                self.funcion2_visual.setChecked(True if self.funcion2_datos.isChecked() else self.funcion2_datos.isChecked())
                self.funcion3_visual.setChecked(True if self.funcion3_datos.isChecked() else self.funcion3_datos.isChecked())
                self.funcion4_visual.setChecked(True if self.funcion4_datos.isChecked() else self.funcion4_datos.isChecked())
                self.funcion5_visual.setChecked(True if self.funcion5_datos.isChecked() else self.funcion5_datos.isChecked())
                self.updatePlots()
            except:
                msgBox = QMessageBox()
                msgBox.setIcon(QMessageBox.Critical)
                msgBox.setText("Error importando datos: Para respuesta temporal 'time' en la primera linea y dos columnas separadas por espacio. Para respuesta en frecuencia 'Freq.' en la primera linea y formato [freq] ([amplitud]dB,[fase]°) ")
                msgBox.setWindowTitle("Error")
                x = msgBox.exec()
                x = msgBox.exec()

    def importCSV(self):
        filepath = QFileDialog.getOpenFileName(self, 'Open file', 'c:\\', "(*.txt, *.csv)")[0]
        if os.path.exists(filepath):
            try:
                type, var1, var2, var3 = parser.spice_parser(filepath)
                name = QInputDialog.getText(self, 'Importar mediciones', 'Nombre de la función:')[0]
                if(type == "Freq."):
                    self.functionList[self.selectedImportFunction].setParsedTF(var1, var2, var3, "CSV", name)
                elif(type == "time"):
                    self.functionList[self.selectedImportFunction].setParsedTemporal(var1, var2, "CSV", name)

                self.updateEquationList()
                self.funcion1_visual.setChecked(True if self.funcion1_datos.isChecked() else self.funcion1_datos.isChecked())
                self.funcion2_visual.setChecked(True if self.funcion2_datos.isChecked() else self.funcion2_datos.isChecked())
                self.funcion3_visual.setChecked(True if self.funcion3_datos.isChecked() else self.funcion3_datos.isChecked())
                self.funcion4_visual.setChecked(True if self.funcion4_datos.isChecked() else self.funcion4_datos.isChecked())
                self.funcion5_visual.setChecked(True if self.funcion5_datos.isChecked() else self.funcion5_datos.isChecked())
                self.updatePlots()
            except:
                msgBox = QMessageBox()
                msgBox.setIcon(QMessageBox.Critical)
                msgBox.setText("Para respuesta temporal 'time' en la primera linea y dos columnas separadas por espacio. Para respuesta en frecuencia 'Freq.' en la primera linea y tres columnas separadas por coma o espacio")
                msgBox.setWindowTitle("Error")
                x = msgBox.exec()

    def selectDataFunction(self, x):
        self.funcion1_datos.setChecked(x==0)
        self.funcion2_datos.setChecked(x==1)
        self.funcion3_datos.setChecked(x==2)
        self.funcion4_datos.setChecked(x==3)
        self.funcion5_datos.setChecked(x==4)
        self.selectedImportFunction = x

    ###Funcion transferencia
    def selectTransferFunction(self, x):
        self.funcion1_tf.setChecked(x==0)
        self.funcion2_tf.setChecked(x==1)
        self.funcion3_tf.setChecked(x==2)
        self.funcion4_tf.setChecked(x==3)
        self.funcion5_tf.setChecked(x==4)
        self.numerator = self.functionList[x].num
        self.denominator = self.functionList[x].denom
        self.updateEquationLabel()
    
    def updateEquationLabel(self):
        numer = self.numerator.copy()
        denom = self.denominator.copy()

        numer.reverse()
        denom.reverse()

        numeratorstr = str(numer[0]) if numer[0] else ""
        denominatorstr = str(denom[0]) if denom[0] else ""

        coefsnum = 1
        coefsden = 1

        for i in range(1, len(numer)):
            if abs(numer[i]) > 1e-20:
                coefsnum += 1
                sign = "+"
                if((i-1) >= 0):
                    sign = " + " if numer[i-1] >= 0 else " "
                termindep = (sign + numeratorstr) if numeratorstr else " "
                numeratorstr = str(numer[i]) + "·s" + self.exponentString(i) + termindep  
        for i in range(1, len(denom)):
            if abs(denom[i]) > 1e-20:
                coefsden += 1
                sign = " + "
                if((i-1) >= 0):
                    sign = " + " if denom[i-1] >= 0 else " "
                termindep = (sign + denominatorstr) if denominatorstr else ""
                denominatorstr = str(denom[i]) + "·s" + self.exponentString(i) + termindep
        self.numerador_label.setText(numeratorstr)
        self.denominador_label.setText(denominatorstr)

    def exponentString(self, x):
        exponents = ["⁰", "¹", "²", "³", "⁴", "⁵", "⁶", "⁷", "⁸", "⁹"]
        x = int(x)
        expstr = exponents[x % 10]
        x = int(floor(x/10))
        while x >= 1:
            expstr = exponents[x % 10] + expstr
            x = int(floor(x/10))
        return expstr

    def acceptTF(self):
        index = 0
        index = 1 if self.funcion2_tf.isChecked() else index
        index = 2 if self.funcion3_tf.isChecked() else index
        index = 3 if self.funcion4_tf.isChecked() else index
        index = 4 if self.funcion5_tf.isChecked() else index

        self.functionList[index].type = "both"

        num = self.numer_edit.text()
        den = self.denom_edit.text()

        nonzero = False

        if num and den:
            self.numerator = [float(i) for i in list(filter(None, num.split(',')))]
            self.denominator = [float(i) for i in list(filter(None, den.split(',')))]

            while len(self.numerator) > 0 and self.numerator[0] == 0:
                self.numerator.pop(0)
            if len(self.numerator) == 0:
                self.numerator = [0]
            while len(self.denominator) > 0 and self.denominator[0] == 0:
                self.denominator.pop(0)
            if len(self.denominator) == 0:
                nonzero = False
            else:
                nonzero = True
                self.updateEquationLabel()

        if nonzero:
            name = QInputDialog.getText(self, 'Crear función', 'Nombre de la función:')[0]
            if len(name) < 1:
                name = "Función " + str(index+1)
            self.functionList[index].setEquation(self.numerator, self.denominator, name)
            self.updateEquationList()
            self.funcion1_visual.setChecked(True if self.funcion1_tf.isChecked() else self.funcion1_visual.isChecked())
            self.funcion2_visual.setChecked(True if self.funcion2_tf.isChecked() else self.funcion2_visual.isChecked())
            self.funcion3_visual.setChecked(True if self.funcion3_tf.isChecked() else self.funcion3_visual.isChecked())
            self.funcion4_visual.setChecked(True if self.funcion4_tf.isChecked() else self.funcion4_visual.isChecked())
            self.funcion5_visual.setChecked(True if self.funcion5_tf.isChecked() else self.funcion5_visual.isChecked())
            self.updatePlots()
        else:
            msgBox = QMessageBox()
            msgBox.setIcon(QMessageBox.Warning)
            msgBox.setText("El denominador debe ser distinto de cero")
            msgBox.setWindowTitle("Error")
            x = msgBox.exec()

    def updateEquationList(self):
        self.origen1_label.setText(self.functionList[0].origin)
        self.origen2_label.setText(self.functionList[1].origin)
        self.origen3_label.setText(self.functionList[2].origin)
        self.origen4_label.setText(self.functionList[3].origin)
        self.origen5_label.setText(self.functionList[4].origin)

        self.funcion1_visual.setEnabled(self.functionList[0].origin != 'Vacío')
        self.funcion2_visual.setEnabled(self.functionList[1].origin != 'Vacío')
        self.funcion3_visual.setEnabled(self.functionList[2].origin != 'Vacío')
        self.funcion4_visual.setEnabled(self.functionList[3].origin != 'Vacío')
        self.funcion5_visual.setEnabled(self.functionList[4].origin != 'Vacío')

        self.funcion1_puntos.setEnabled(self.functionList[0].origin != "H(s)" and self.funcion1_visual.isEnabled())
        self.funcion2_puntos.setEnabled(self.functionList[1].origin != "H(s)" and self.funcion2_visual.isEnabled())
        self.funcion3_puntos.setEnabled(self.functionList[2].origin != "H(s)" and self.funcion3_visual.isEnabled())
        self.funcion4_puntos.setEnabled(self.functionList[3].origin != "H(s)" and self.funcion4_visual.isEnabled())
        self.funcion5_puntos.setEnabled(self.functionList[4].origin != "H(s)" and self.funcion5_visual.isEnabled())

    def eraseTF(self):
        index = 0
        index = 1 if self.funcion2_tf.isChecked() else index
        index = 2 if self.funcion3_tf.isChecked() else index
        index = 3 if self.funcion4_tf.isChecked() else index
        index = 4 if self.funcion5_tf.isChecked() else index

        self.numerator = [0]
        self.denominator = [0]

        self.functionList[index].eraseEquation()

        self.updateEquationLabel()

        self.origen1_label.setText(self.functionList[0].origin)
        self.origen2_label.setText(self.functionList[1].origin)
        self.origen3_label.setText(self.functionList[2].origin)
        self.origen4_label.setText(self.functionList[3].origin)
        self.origen5_label.setText(self.functionList[4].origin)

        self.updateEquationList()

    ###Graficos
    def updatePlots(self):
        try:
            self.seePlots()
            
            self.axes_amp.clear()
            self.axes_fase.clear()
            self.axes_pz.clear()
            self.axes_temp.clear()

            fview = [self.funcion1_visual.isChecked(), self.funcion2_visual.isChecked(), self.funcion3_visual.isChecked(), self.funcion4_visual.isChecked(), self.funcion5_visual.isChecked()]
            pview = [self.funcion1_puntos.isChecked(), self.funcion2_puntos.isChecked(), self.funcion3_puntos.isChecked(), self.funcion4_puntos.isChecked(), self.funcion5_puntos.isChecked()]
            
            for i in range(len(self.functionList)):
                f = self.functionList[i]

                if f.origin == "H(s)" and self.plots_tabs.currentIndex() == 1:
                    z, p, k = signal.tf2zpk(f.num,f.denom)
                    self.axes_pz.scatter(np.real(z), np.imag(z), marker = 'o', s= 90, alpha=None, label = "ceros " + f.name)
                    self.axes_pz.scatter(np.real(p), np.imag(p), marker = 'x', s= 90, alpha=None , label = "polos " + f.name)

            if self.plots_tabs.currentIndex() == 0:
                for i in range(len(self.functionList)):
                    if fview[i]:
                        f = self.functionList[i]
                        if (f.type == "Freq.") or (f.type == "both"):
                            if f.origin == "H(s)":
                                H = signal.TransferFunction(f.num, f.denom)
                                lowerfreq = float(self.minx1_edit.text())*2*pi if self.hz_button.isChecked() else float(self.minx1_edit.text())
                                higherfreq = float(self.maxx1_edit.text())*2*pi if self.hz_button.isChecked() else float(self.maxx1_edit.text())
                                x = logspace((log10(lowerfreq)), (log10(higherfreq)), num = 1000)
                                Bode = signal.bode(H, x)
                                freq = Bode[0] / (2* pi) if self.hz_button.isChecked() else Bode[0]
                                if self.logaritmic_button.isChecked():
                                    self.axes_amp.semilogx(freq, Bode[1], label = f.name)
                                    self.axes_fase.semilogx(freq, Bode[2], label = f.name)
                                else:
                                    self.axes_amp.plot(freq, Bode[1], label = f.name)
                                    self.axes_fase.plot(freq, Bode[2], label = f.name)

                            if f.origin == "Spice":
                                frequency = f.var1 if self.hz_button.isChecked() else [x*2*pi for x in f.var1]
                                if not pview[i]:
                                    if self.logaritmic_button.isChecked():
                                        self.axes_amp.semilogx(frequency, f.var2, label = f.name)
                                        self.axes_fase.semilogx(frequency, f.var3, label = f.name)
                                    else:
                                        self.axes_amp.plot(frequency, f.var2, label = f.name)
                                        self.axes_fase.plot(frequency, f.var3, label = f.name)
                                else:
                                    self.axes_amp.scatter(frequency, f.var2, marker = 'o', alpha=None, label = f.name)
                                    self.axes_fase.scatter(frequency, f.var3, marker = 'o', alpha=None, label = f.name)
                                    if self.logaritmic_button.isChecked():
                                        self.axes_amp.set_xscale('log')
                                        self.axes_fase.set_xscale('log')

                            
                            if f.origin == "CSV":
                                frequency = f.var1 if self.hz_button.isChecked() else [x*2*pi for x in f.var1]
                                if not pview[i]:
                                    if self.logaritmic_button.isChecked():
                                        self.axes_amp.semilogx(frequency, f.var2, label = f.name)
                                        self.axes_fase.semilogx(frequency, f.var3, label = f.name)
                                    else:
                                        self.axes_amp.plot(frequency, f.var2, label = f.name)
                                        self.axes_fase.plot(frequency, f.var3, label = f.name)
                                else:
                                    self.axes_amp.scatter(frequency, f.var2, marker = 'o', alpha=None, label = f.name)
                                    self.axes_fase.scatter(frequency, f.var3, marker = 'o', alpha=None, label = f.name)
                                    if self.logaritmic_button.isChecked():
                                        self.axes_amp.set_xscale('log')
                                        self.axes_fase.set_xscale('log')

                self.axes_amp.set_xlim(float(self.minx1_edit.text()), float(self.maxx1_edit.text()))
                self.axes_amp.autoscale(enable=True, axis='y', tight=None) if (float(self.miny1_edit.text()) == 0) and (float(self.maxy1_edit.text()) == 0) else self.axes_amp.set_ylim(float(self.miny1_edit.text()), float(self.maxy1_edit.text()))
                self.axes_fase.set_xlim(float(self.minx2_edit.text()), float(self.maxx2_edit.text()))
                self.axes_fase.autoscale(enable=True, axis='y', tight=None) if (float(self.miny2_edit.text()) == 0) and (float(self.maxy2_edit.text()) == 0) else self.axes_fase.set_ylim(float(self.miny2_edit.text()), float(self.maxy2_edit.text()))

                self.axes_amp.set_xlabel(self.etiqx1_edit.text(), fontsize= int(self.fontsizelabels_edit.text()))
                self.axes_amp.set_ylabel(self.etiqy1_edit.text(), fontsize= int(self.fontsizelabels_edit.text()))
                self.axes_amp.set_title(self.titulo1_edit.text(), fontsize= int(self.fontsizetitles_edit.text()))
                self.axes_fase.set_xlabel(self.etiqx2_edit.text(), fontsize= int(self.fontsizelabels_edit.text()))
                self.axes_fase.set_ylabel(self.etiqy2_edit.text(), fontsize= int(self.fontsizelabels_edit.text()))
                self.axes_fase.set_title(self.titulo2_edit.text(), fontsize= int(self.fontsizetitles_edit.text()))

                self.axes_amp.grid(False, which='both')
                self.axes_fase.grid(False, which='both')
                if self.grillasimple_button.isChecked():
                    self.axes_amp.grid(True, which='major')
                    self.axes_fase.grid(True, which='major')
                if self.grillacompleta_button.isChecked():
                    self.axes_amp.grid(True, which='both')
                    self.axes_fase.grid(True, which='both')

                self.axes_amp.axhline(linewidth=1, color='k')
                self.axes_amp.axvline(linewidth=1, color='k')
                self.axes_fase.axhline(linewidth=1, color='k')
                self.axes_fase.axvline(linewidth=1, color='k')

                self.axes_amp.legend(fontsize= int(self.fontsizelegend_edit.text()))
                self.axes_fase.legend(fontsize= int(self.fontsizelegend_edit.text()))
                self.figure_amp.tight_layout()
                self.figure_fase.tight_layout()
                self.canvas_amp.draw()
                self.canvas_fase.draw()

            elif self.plots_tabs.currentIndex() == 1:
                for i in range(len(self.functionList)):
                    if fview[i]:
                        f = self.functionList[i]
                        if (f.type == "time") or (f.type == "both"):
                            if f.origin == "H(s)":
                                entrytype = self.entrada_combobox.currentText()
                                amplitude = float(self.amp_edit.text())
                                frequency = float(self.freq_edit.text())
                                dutycycle = float(self.duty_edit.text())
                                maxtime = 10 if not frequency else 10 * 1/frequency
                                t = np.linspace(0, maxtime, 1000)
                                if entrytype == "Senoide":
                                    u = np.sin(2* pi * frequency * t) * amplitude
                                elif entrytype == "Pulso":
                                    u = np.heaviside(t,1) * amplitude
                                elif entrytype == "Pulso periódico":
                                    u = signal.square(2 * pi * frequency * t, duty = dutycycle) * amplitude
                                elif entrytype == "Diente de sierra":
                                    u = signal.sawtooth(2 * pi * frequency * t, width = dutycycle) * amplitude
                                elif entrytype == "Diente de sierra":
                                    u = signal.sawtooth(2 * pi * frequency * t, width = dutycycle) * amplitude
                                elif entrytype == "Impulso unitario":
                                    u = signal.unit_impulse(1000) * amplitude
                                H = signal.TransferFunction(f.num, f.denom)

                                toux, out, xout = signal.lsim(H, U=u, T=t)
                                self.axes_temp.plot(toux, out, label = f.name)

                            if f.origin == "Spice":
                                time = f.var1
                                if not pview[i]:
                                    self.axes_temp.plot(time, f.var2, label = f.name)
                                else:
                                    self.axes_temp.scatter(time, f.var2, marker = 'o', alpha=None, label = f.name)
                            
                            if f.origin == "CSV":
                                time = f.var1
                                if not pview[i]:
                                    self.axes_temp.plot(time, f.var2, label = f.name)
                                else:
                                    self.axes_temp.scatter(time, f.var2, marker = 'o', alpha=None, label = f.name)

                self.axes_temp.autoscale(enable=True, axis='x', tight=None) if (float(self.minx2_edit.text()) == 0) and (float(self.maxx2_edit.text()) == 0) else self.axes_temp.set_xlim(float(self.minx2_edit.text()), float(self.maxx2_edit.text()))
                self.axes_temp.autoscale(enable=True, axis='y', tight=None) if (float(self.miny2_edit.text()) == 0) and (float(self.maxy2_edit.text()) == 0) else self.axes_temp.set_ylim(float(self.miny2_edit.text()), float(self.maxy2_edit.text()))
                self.axes_pz.autoscale(enable=True, axis='x', tight=None) if (float(self.minx1_edit.text()) == 0) and (float(self.maxx1_edit.text()) == 0) else self.axes_pz.set_xlim(float(self.minx1_edit.text()), float(self.maxx1_edit.text()))
                self.axes_pz.autoscale(enable=True, axis='y', tight=None) if (float(self.miny1_edit.text()) == 0) and (float(self.maxy1_edit.text()) == 0) else self.axes_pz.set_ylim(float(self.miny1_edit.text()), float(self.maxy1_edit.text()))

                self.axes_temp.set_xlabel(self.etiqx2_edit.text(), fontsize= int(self.fontsizelabels_edit.text()))
                self.axes_temp.set_ylabel(self.etiqy2_edit.text(), fontsize= int(self.fontsizelabels_edit.text()))
                self.axes_temp.set_title(self.titulo2_edit.text(), fontsize= int(self.fontsizetitles_edit.text()))
                self.axes_pz.set_xlabel(self.etiqx1_edit.text(), fontsize= int(self.fontsizelabels_edit.text()))
                self.axes_pz.set_ylabel(self.etiqy1_edit.text(), fontsize= int(self.fontsizelabels_edit.text()))
                self.axes_pz.set_title(self.titulo1_edit.text(), fontsize= int(self.fontsizetitles_edit.text()))

                self.axes_temp.grid(False, which='both')
                self.axes_pz.grid(False, which='both')

                if self.grillasimple_button.isChecked():
                    self.axes_temp.grid(True, which='major')
                    self.axes_pz.grid(True, which='major')
                if self.grillacompleta_button.isChecked():
                    self.axes_temp.grid(True, which='both')
                    self.axes_pz.grid(True, which='both')

                self.axes_temp.axhline(linewidth=1, color='k')
                self.axes_temp.axvline(linewidth=1, color='k')
                self.axes_pz.axhline(linewidth=1, color='k')
                self.axes_pz.axvline(linewidth=1, color='k')

                self.axes_temp.legend(fontsize= int(self.fontsizelegend_edit.text()))
                self.figure_temp.tight_layout()
                self.canvas_temp.draw()
                self.axes_pz.legend(fontsize= int(self.fontsizelegend_edit.text()))
                self.figure_pz.tight_layout()
                self.canvas_pz.draw()
        except:
            msgBox = QMessageBox()
            msgBox.setIcon(QMessageBox.Critical)
            msgBox.setText("No puede haber entradas vacias, logaritmos negativos, entradas con ',' , etc.")
            msgBox.setWindowTitle("Error")
            x = msgBox.exec()
    
    def tabChanged(self):
        if self.plots_tabs.currentIndex() == 0:
            self.minx1_edit.setText("1e-1")
            self.maxx1_edit.setText("1e4")
            self.minx2_edit.setText("1e-1")
            self.maxx2_edit.setText("1e4")
            self.miny1_edit.setText("0")
            self.maxy1_edit.setText("0")
            self.miny2_edit.setText("0")
            self.maxy2_edit.setText("0")
            self.titulo1_edit.setText("Amplitud")
            self.titulo2_edit.setText("Fase")
            self.etiqx1_edit.setText("Frequencia[Hz]") if self.hz_button.isChecked() else self.etiqx1_edit.setText("Frequencia[rad/s]")
            self.etiqy1_edit.setText("|H(s)| [dB]")
            self.etiqx2_edit.setText("Frequencia[Hz]") if self.hz_button.isChecked() else self.etiqx2_edit.setText("Frequencia[rad/s]")
            self.etiqy2_edit.setText("Fase [°]")
        elif self.plots_tabs.currentIndex() == 1:
            self.minx1_edit.setText("0")
            self.maxx1_edit.setText("0")
            self.minx2_edit.setText("0")
            self.maxx2_edit.setText("0")
            self.miny1_edit.setText("0")
            self.maxy1_edit.setText("0")
            self.miny2_edit.setText("0")
            self.maxy2_edit.setText("0")
            self.titulo1_edit.setText("Polos y Ceros")
            self.titulo2_edit.setText("Respuesta Temporal")
            self.etiqx1_edit.setText('\u03C3')
            self.etiqy1_edit.setText("j"+'\u03C9')
            self.etiqx2_edit.setText("Tiempo[s]")
            self.etiqy2_edit.setText("Tension[V]")
            self.freq_edit.setText(("0"))
            self.amp_edit.setText(("0"))
            self.duty_edit.setText(("0"))
        
        self.updatePlots()

    def isHzorRads(self):
        if self.plots_tabs.currentIndex() == 0:
            self.etiqx1_edit.setText("Frequencia[Hz]") if self.hz_button.isChecked() else self.etiqx1_edit.setText("Frequencia[rad/s]")
            self.etiqx2_edit.setText("Frequencia[Hz]") if self.hz_button.isChecked() else self.etiqx2_edit.setText("Frequencia[rad/s]")
            self.updatePlots()

    def seePlots(self):
        if self.plots_tabs.currentIndex() == 0:
            self.bodeamplitud_widget.setVisible(self.seeg1_button.isChecked())
            self.bodefase_widget.setVisible(self.seeg2_button.isChecked())
        if self.plots_tabs.currentIndex() == 1:
            self.polosyceros_widget.setVisible(self.seeg1_button.isChecked())
            self.rtatemporal_widget.setVisible(self.seeg2_button.isChecked())


################################################################

if __name__ == "__main__":
    app = QtWidgets.QApplication([])
    window = MainWindow()
    window.show()
    app.exec_()

################################################################