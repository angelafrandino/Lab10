from database.dao import DAO
import networkx as nx
from database.dao import DAO

class Model:
    def __init__(self):
        self._nodes = None
        self._edges = None
        self._id_map = {}
        self.G = nx.Graph()

    def costruisci_grafo(self, threshold):
        """
        Costruisce il grafo (self.G) inserendo tutte le Filiali (i nodi) presenti e filtrando i Collegamenti con
        importo medio per bonifico >= threshold (euro)
        """
        # TODO
        self.G.clear()

        #carico filiali e le inserisco come nodi del grafo
        self._nodes = DAO.get_filiale()
        if self._nodes is None:
            return

        self._id_map = {f.id: f for f in self._nodes}
        self.G.add_nodes_from(self._nodes)

        #recupero i bonifici, li sommo e ne faccio la media

        bonifici = DAO.get_bonifico()
        if bonifici is None:
            return

        aggregati = {}  #chiave: (id_min, id_max) -> valore: [somma_importi, num_bonifici]
        for b in bonifici:
            if b.id_filiale_origine == b.id_filiale_destinazione:
                continue

            #ordino la chiave in modo da avere la filiale con l'id più basso sempre prima (così non calcolo sia A->B che B->A)
            chiave = (
                min(b.id_filiale_origine, b.id_filiale_destinazione),
                max(b.id_filiale_origine, b.id_filiale_destinazione)
            )
            if chiave not in aggregati:
                aggregati[chiave] = [0.0, 0]

            aggregati[chiave][0] += float(b.importo)
            aggregati[chiave][1] += 1

        for (id1, id2), (somma, conteggio) in aggregati.items():
            importo_medio = somma / conteggio
            if importo_medio >= threshold:
                u = self._id_map[id1]
                v = self._id_map[id2]
                self.G.add_edge(u, v, weight=importo_medio)

        self._edges = list(self.G.edges(data=True))

    def get_num_edges(self):
        """
        Restituisce il numero di Collegamenti (edges) del grafo
        :return: numero di edges del grafo
        """
        # TODO
        return self.G.number_of_edges()

    def get_num_nodes(self):
        """
        Restituisce il numero di Filiali (nodi) del grafo
        :return: numero di nodi del grafo
        """
        # TODO
        return self.G.number_of_nodes()

    def get_all_edges(self):
        """
        Restituisce tutti i Collegamenti (gli edges) con i corrispondenti pesi
        :return: gli edges del grafo con gli attributi (il weight)
        """
        # TODO
        return self.G.edges(data=True)
