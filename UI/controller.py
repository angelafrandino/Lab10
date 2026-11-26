import flet as ft
from UI.view import View
from model.model import Model


class Controller:
    def __init__(self, view: View, model: Model):
        self._view = view
        self._model = model

    def mostra_collegamenti(self, e):
        """
        Funzione che controlla prima se il valore dell'importo inserito sia valido (es. non deve essere una stringa) e
        poi popola "self._view.lista_visualizzazione" con le seguenti info
        * Numero di Filiali presenti
        * Numero di Collegamenti
        * Lista di Collegamenti che superano l'importo indicato come soglia
        """
        # TODO
        try:
            soglia = float(self._view.importo_medio_minimo.value)
            if soglia < 0 or soglia is None:
                self._view.show_alert("Inserire un importo maggiore o uguale a zero.")
                return
        except (ValueError, TypeError):
            self._view.show_alert("Inserire un valore numerico valido.")
            return

        self._model.costruisci_grafo(soglia)

        self._view.lista_visualizzazione.controls.clear()
        self._view.lista_visualizzazione.controls.append(
            ft.Text(f"Numero di filiali: {self._model.get_num_nodes()}")
        )
        self._view.lista_visualizzazione.controls.append(
            ft.Text(f"Numero di collegamenti: {self._model.get_num_edges()}")
        )

        for i, (u, v, data) in enumerate(self._model.get_all_edges(), start=1):
            self._view.lista_visualizzazione.controls.append(
                ft.Text(f"{i}) [{u} -> {v}] -- Importo medio per bonifico: € {data['weight']:.2f}")
            )

        self._view.update()