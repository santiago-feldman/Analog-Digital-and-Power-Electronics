class myFunction():
    def __init__(self):
        self.origin = "Vacío"
        self.name = "Función"
        self.num = [0]
        self.denom = [0]
        self.type = "both"

        # Datos obtenidos de los parsers
        self.var1 = []      #time o freq
        self.var2 = []      #variable o amplitud
        self.var3 = []    #vacio o fase

    def setParsedTF(self, parse_freq, parse_abs, parse_phase, origin, name):
        self.origin = origin
        self.var1 = parse_freq
        self.var2 = parse_abs
        self.var3 = parse_phase
        self.name = name
        self.type = "Freq."

    def setParsedTemporal(self, parse_time, parse_var, origin, name):
        self.origin = origin
        self.var1 = parse_time
        self.var2 = parse_var
        self.name = name
        self.type = "time"

    def setEquation(self, num, den, name):
        self.origin = "H(s)"
        self.num = num.copy()
        self.denom = den.copy()
        self.name = name

    def eraseEquation(self):
        if self.origin == "H(s)":
            self.__init__()
