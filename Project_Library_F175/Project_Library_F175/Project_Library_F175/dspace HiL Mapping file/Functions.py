#2012-02-20
# Dezimal nach Binaer
def dec2bin(decimal):
    decimalNumber = decimal
    quotient = 1
    remainder = 0
    dec2bin = [0,0,0,0,0,0,0,0]
    Bit = 7

    while quotient != 0:
        remainder = decimalNumber % 2 
        quotient = decimalNumber / 2 
        decimalNumber = quotient 
        dec2bin[Bit] = remainder
        Bit = Bit - 1
    return dec2bin

# String nach Dezimal
def string2dec(string):
    dec = int(string,16)
    return dec2bin(dec)

#ermitteln des ersten Vorkommens eines Wertes in einem Signal
def ZeitDesErstenVorkommens(Wert,Signal, Operator):
    counter = 0
    Stelle = 0
    ersteStelle = 0
    for i in Signal[1]:
        if i == Wert and Operator == 'gleich':
            ersteStelle = counter
            break
        if i <= Wert and Operator == 'kleiner gleich':
            ersteStelle = counter
            break
        if i >= Wert and Operator == 'groesser gleich':
            ersteStelle = counter
            break
        else:
            pass
        counter = counter + 1
    return Signal[0][ersteStelle]

#ermitteln, ob der gewuenschte Wert im Signal vorhanden ist	
def IstWertInSignal(Wert, Signal, Operator):
    counter = 0
    Ergebnis = 'Wert nicht vorhanden'
    for i in Signal[1]:
        if i == Wert and Operator == 'gleich':
            Ergebnis = 'Wert vorhanden'
            break
        elif i <= Wert and Operator == 'kleiner gleich':
            Ergebnis = 'Wert vorhanden'
            break
        elif i >= Wert and Operator == 'groesser gleich':
            Ergebnis = 'Wert vorhanden'
            break
        else:
            pass
    counter = counter + 1
    return Ergebnis

########################################################################
# Read Value by Name from Parameters, Adaptions or Coding
#
def readParameterValue(ParameterName):
    ParameterValue = 0
    try:
        if MQB_Variant == "VW":
            ParameterValue = (GlobaleParameterwerte[ParameterName][3][0])*(GlobaleParameterwerte[ParameterName][2])
        else:   #Audi
            ParameterValue = (GlobaleParameterwerte[ParameterName][3][1])*(GlobaleParameterwerte[ParameterName][2])
    except:
        try:
            ParameterValue = (ECU_Adaptions[ParameterName][8])*(ECU_Adaptions[ParameterName][7])
        except:
            ParameterValue = ECU_Coding[ParameterName][3]
    return ParameterValue


########################################################################
# get single bit from an integer value
#
def getBit(x, bit):
    return (x >> bit) & 0x01


########################################################################
# set a single bit in an integer to specified value (defailt 1)
#
def setBit(x, bit, value = 1):
    if value != 0: value = 1
    return x & ~(1 << bit) | (value << bit)


########################################################################
# clear a single bit in an integer value
#
def clrBit(x, bit):
    return x & ~(1 << bit)

########################################################################

### dSPACE CAL-Desk-Funktionen
###
### Compare Service-Identification contained in the Results (CalDeskD3Examples
### CompareAndDecide.CompareAndDecide.ReadIdentification.Results) with the 
### Data Object, IdentificationValue (DTS7Examples.CompareAndDecide.IdentificationValue).
### **********************************************************************************
##import asamd3
### asamd3 (%DSPACE_ROOT%/)
##CONST = asamd3.constants
### Initialize _Responseparameters 
##_Responseparameters = {}
##
### ***************************************************************************
### GetResponseparametersValues
##def GetResponseparametersValues(Result):
##    global _Responseparameters
##    _Responseparameters = {}
##    # Get Responses from Result 
##    Responses = Result.Responses
##    for Index in range(Responses.Count):
##        Response = Responses.GetItemByIndex(Index)
##        # Get ResponseParameters     
##        ResponseParameters  =  Response.ResponseParameters
##        for Index in range(ResponseParameters.Count):
##            ResponseParameter = ResponseParameters.GetItemByIndex(Index)
##            GetResponseParameterValue(ResponseParameter)
##    return _Responseparameters
##
##      
### ***************************************************************************
### GetResponseParameterValue
##def GetResponseParameterValue(ResponseParameter):
##    # Get Parameters 
##    Parameters = ResponseParameter.Parameters
##    if Parameters.Count > 0:
##        for Counter in range(Parameters.Count):
##            GetResponseParameterValue(Parameters.GetItemByIndex(Counter))        
##    else:
##        _Responseparameters[ResponseParameter.ShortName] = ResponseParameter.Value.ValueAsString 
##    return _Responseparameters
##
### ***************************************************************************
### GetResponseCode
##def GetResponseCode(Result):
##    return Result.Responses.GetItemByIndex(0).State

###############################################################################
# enumSamples
#
def enumSamples(samples, step = 1):
    k = len(samples[x])
    r = []
    
    if step < 0:     r = range(k - 1, -1, step)
    elif step == 0:  r = range(0, k)
    else:            r = range(0, k, step)
    
    for n in r:
        d = 0
        while d != None:
            m = n + d
            
            if m < 0:    p = [samples[x][0] + m,          samples[y][0]]
            elif m < k:  p = [samples[x][m],              samples[y][m]]
            else:        p = [samples[x][-1] + m - k + 1, samples[y][-1]]
            
            d = yield m, p


###############################################################################
# enumSegments
#
def enumSegments(samples, dir = 0, step = 1):
    e = enumSamples(samples, step)
    
    for n0, p0 in e:
        d = dir
        while d != None:
            if d < 0:     d0, d1 = d,     d + 1
            elif d == 0:  d0, d1 = d,     d
            else:         d0, d1 = d - 1, d
            
            n1, p1 = e.send(d0)
            n2, p2 = e.send(d1)
            d = yield n0 + d, [p1, p2]


###############################################################################
# gerade
#
def gerade(s):
    p0, p1 = s[0], s[1]
    try:    a = (p1[y] - p0[y]) / (p1[x] - p0[x])
    except: a = 0.0
    return [a, p0[y] - a * p0[x]]


###############################################################################
# compact
#
def compact(samples):
    e0 = enumSegments(samples, -1, -1)
    for n, s in e0:
        if (s[0][x] == s[1][x]) and (s[0][y] == s[1][y]):
            del samples[x][n]
            del samples[y][n]
    
    e1 = enumSegments(samples, -1, -1)
    for n0, s0 in e1:
        n1, s1 = e1.send(1)
        g0, g1 = gerade(s0), gerade(s1)
        n = n0 + 1
        if (g0[a] == g1[a]) and (n != 0) and (n != len(samples[x]) - 1):
            del samples[x][n]
            del samples[y][n]
