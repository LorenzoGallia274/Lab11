import networkx as nx
from database.dao import DAO
from collections import deque as dq


class Model:
    def __init__(self):
        self.G = nx.Graph()
        # dizionario vuoto che avrà come chiave id_stazione
        # serve a cercare le stazioni per id
        self.id_map = {}
        # chiamo dal dao la lista delle stazioni (tutte)
        stazioni = DAO.get_stazioni()
        if stazioni is None:
            print('ERRORE')
        else:
            # scorro gli oggetti stazione presenti nella lista
            for s in stazioni:
                # riempio il dizionario
                self.id_map[s.id] = s



    def build_graph(self, year: int):
        """
        Costruisce il grafo (self.G) delle stazioni considerando solo le tratte
        con campo `anno` <= year passato come argomento.
        Quindi il grafo avrà solo i nodi che appartengono almeno ad una tratta, non tutti quelli disponibili.
        :param year: anno limite fino al quale selezionare le tratte da includere.
        """
        # TODO
        # svuoto il dizionario (ricerche precedenti)
        self.G.clear()
        # chiamo dal dao la lista delle tratte filtrate
        tratte_filtrate = DAO.get_tratte_filtrate(year)
        if tratte_filtrate is not None:
            # scorro le tratte filtrate
            for t in tratte_filtrate:
                # tramite il dizionario delle stazioni traduco l'id della prima stazione nel corrispondente oggetto Stazione
                s1 =self.id_map[t.id_stazione1]
                # tramite il dizionario delle stazioni traduco l'id della seconda stazione nel corrispondente oggetto Stazione
                s2 =self.id_map[t.id_stazione2]
                # aggiungo un arco tra s1 e s2
                self.G.add_edge(s1,s2)


    def get_nodes(self):
        """
        Restituisce la lista delle stazioni presenti nel grafo.
        :return: lista delle stazioni presenti nel grafo.
        """
        # TODO
        # estraggo i nodi e li ordino tramite l'id di ciascuna stazione come chiave
        return sorted(self.G.nodes(), key=lambda s:s.id)

    def get_num_neighbors(self, node):
        """
        Restituisce il grado (numero di vicini diretti) del nodo stazione.
        :param node: una stazione (cioè un nodo del grafo)
        :return: numero di vicini diretti del nodo indicato
        """
        # TODO

        return len(list(self.G.neighbors(node)))

    def get_num_connected_components(self):
        """
        Restituisce il numero di componenti connesse del grafo.
        :return: numero di componenti connesse
        """
        # TODO
        return len(list(nx.connected_components(self.G)))

    def get_reachable(self, start):
        """
        Deve eseguire almeno 2 delle 3 tecniche indicate nella traccia:
        * Metodi NetworkX: `dfs_tree()`, `bfs_tree()`
        * Algoritmo ricorsivo DFS
        * Algoritmo iterativo
        per ottenere l'elenco di stazioni raggiungibili da `start` e deve restituire uno degli elenchi calcolati.
        :param start: nodo di partenza, da non considerare nell'elenco da restituire.

        ESEMPIO
        a = self.get_reachable_bfs_tree(start)
        b = self.get_reachable_iterative(start)
        b = self.get_reachable_recursive(start)

        return a
        """
        # TODO
        a= self.get_reachable_bfs_tree(start)
        b = self.get_reachable_iterative(start)
        # confronto le due tecniche trasformandole in set
        # ignora l'ordine e restituisce true se coincidono
        print(set(a)==set(b))
        # return una delle due (equivalenti)
        return a


    # tecnica 1: trova le stazioni raggiungibili sfruttando l'albero di visita in ampiezza di nx (bfs_tree)
    def get_reachable_bfs_tree(self,start):
        # genero un albero = grafo orientato con tutti i nodi raggiungibili da start
        albero = nx.bfs_tree(self.G,start)
        # estraggo i nodi dall'albero e li trasformo in lista
        l_albero = list(albero.nodes())
        # rimuovo dalla lista il nodo di partenza (start/stazione di partenza)
        # perché non è una destinazione
        l_albero.remove(start)
        return l_albero
    # tecnica 2: trova le stazioni raggiungibili con visita bfs manuale tramite coda
    def get_reachable_iterative(self,start):
        # creo la lista dei nodi già visitati con inserito start
        visitati = [start]
        # creo la coda dei nodi ancora da esplorare inizializzandolo con start
        da_visitare = dq([start])
        # continua il ciclo finchè rimangono stazioni
        while len(da_visitare)!=0:
            # estraggo e rimuovo la stazione più vecchia in testa alla coda
            nodo_corrente = da_visitare.popleft()
            # scorro le stazioni 'vicine' direttamente collegate a nodo_corrente
            for vicino in self.G.neighbors(nodo_corrente):
                # se vicino non è ancora stato percorso
                if vicino not in visitati:
                    # lo aggiungo ai nodi visitati
                    visitati.append(vicino)
                    # accodo vicino anche in da_visitare per poi scorrere i suoi nodi vicini
                    da_visitare.append(vicino)
        # rimuovo la stazione di partenza
        visitati.remove(start)
        # dlenco stazioni raggiungibili
        return visitati



