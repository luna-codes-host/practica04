from typing import List, Dict


class LibroDiario:
    """
    Clase que gestiona transacciones contables de ingresos y egresos.
    """

    def __init__(self) -> None:
        """Inicializa la lista de transacciones."""
        self.transacciones: List[Dict] = []

    def agregar_transaccion(
        self, fecha: str, descripcion: str, monto: float, tipo: str
    ) -> None:
        """
        Agrega una transacción al libro diario.

        :param fecha: Fecha de la transacción.
        :param descripcion: Detalle de la operación.
        :param monto: Valor monetario positivo.
        :param tipo: 'ingreso' o 'egreso'.
        """
        if tipo not in ("ingreso", "egreso"):
            raise ValueError("Tipo debe ser 'ingreso' o 'egreso'.")

        if monto <= 0:
            raise ValueError("El monto debe ser positivo.")

        self.transacciones.append(
            {
                "fecha": fecha,
                "descripcion": descripcion,
                "monto": monto,
                "tipo": tipo,
            }
        )

    def calcular_resumen(self) -> Dict[str, float]:
        """
        Calcula el total de ingresos y egresos.

        :return: Diccionario con totales.
        """
        ingresos: float = 0.0
        egresos: float = 0.0

        for transaccion in self.transacciones:
            if transaccion["tipo"] == "ingreso":
                ingresos += transaccion["monto"]
            else:
                egresos += transaccion["monto"]

        return {"ingresos": ingresos, "egresos": egresos}
