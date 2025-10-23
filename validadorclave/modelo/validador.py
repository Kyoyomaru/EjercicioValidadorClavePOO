from abc import ABC, abstractmethod
from validadorclave.modelo.errores import ValidadorError, NoCumpleLongitudMinimaError, NoTieneLetraMayusculaError, \
    NoTieneLetraMinusculaError, NoTieneCaracterEspecialError, NoTieneNumeroError, NoTienePalabraSecretaError


class ReglaValidacion(ABC):
    @abstractmethod
    def __init__(self,longitud_minima: int):
       self._longitud_esperada = longitud_minima

    def _validar_longitud(self,clave)->bool:
        return len(clave) >= self._longitud_esperada

    def _contiene_mayuscula(self,clave):
        return any(c.isupper() for c in clave)

    def _contiene_minuscula(self,clave):
       return any(c.islower() for c in clave)

    def _contiene_numero(self,clave):
       return any(c.isdigit() for c in clave)

class ReglaValidacionGanimedes(ReglaValidacion):
    def __init__(self):
        super().__init__(8)

    def contiene_caracter_especial(self,clave):
        especiales = "@$%#_"
        return any(c in especiales for c in clave)
    def es_valida(self,clave:str)->bool:
        if not self._validar_longitud(clave):
            raise NoCumpleLongitudMinimaError(clave)
        if not self._contiene_mayuscula(clave):
            raise NoTieneLetraMayusculaError(clave)
        if not self._contiene_minuscula(clave):
            raise NoTieneLetraMinusculaError(clave)
        if not self._contiene_numero(clave):
            raise NoTieneNumeroError(clave)
        if not self.contiene_caracter_especial(clave):
            raise NoTieneCaracterEspecialError(clave)
        return True

    def es_valida(self,clave):
        if not self.validar_longitud(clave):
            raise NoCumpleLongitudMinimaError()
        if not self.contiene_mayuscula(clave):
            raise NoTieneLetraMayusculaError()
        if not self.contiene_minuscula(clave):
            raise NoTieneLetraMinusculaError()
        if not self.contiene_numero(clave):
            raise NoTieneNumeroError()
        if not self.contiene_caracter_especial(clave):
            raise NoTieneCaracterEspecialError()
        return True

class ReglaValidacionCalisto(ReglaValidacion):
    def __init__(self):
        super().__init__(6)
    def contiene_calisto(self,clave):
        clave_lower=clave.lower()
        return"calisto" in clave_lower and clave_lower != "calisto"

    def es_valida(self,clave):
        if not self._validar_longitud(clave):
            raise NoCumpleLongitudMinimaError()
        if not self._contiene_numero(clave):
            raise NoTieneNumeroError(clave)
            raise NoTieneLetraMayusculaError()
        if not self.contiene_calisto(clave):
            raise NoTienePalabraSecretaError()
        return True

    def contiene_calisto(self, clave):
        clave_lower = clave.lower()
        print("DEBUG:", clave_lower)
        if "calisto" in clave_lower and clave_lower != "calisto":
            print("DEBUG: contiene calisto -> True")
            return True
        print("DEBUG: contiene calisto -> False")
        return False



class Validador:
    def __init__(self,regla):
        self.regla = regla

    def es_valida(self,clave):
        try:
            return self.regla.es_valida(clave)
        except ValidadorError:
            return False