from database.DB_connect import DBConnect
from model.stazione import Stazione
from model.tratta import Tratta

class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """
    # TODO
    @staticmethod
    def get_stazioni():
        cnx = DBConnect.get_connection()
        result = []

        if cnx is None:
            print("❌ Errore di connessione al database.")
            return None

        cursor = cnx.cursor(dictionary=True)
        query = (""" select *
                    from stazione
        """)
        try:
            cursor.execute(query)
            for row in cursor:
                stazione = Stazione(**row)
                result.append(stazione)
        except Exception as e:
            print(f"Errore durante la query get_stazioni: {e}")
            result = None
        finally:
            cursor.close()
            cnx.close()

        return result

    @staticmethod
    def get_tratte_filtrate(anno):
        cnx = DBConnect.get_connection()
        result = []

        if cnx is None:
            print("❌ Errore di connessione al database.")
            return None

        cursor = cnx.cursor(dictionary=True)
        query = (""" select *
                    from tratta 
                    where anno<=%s
                    
        """)
        try:
            cursor.execute(query, (anno,))
            for row in cursor:
                tratta = Tratta(**row)
                result.append(tratta)
        except Exception as e:
            print(f"Errore durante la query get_tratte_filtrate: {e}")
            result = None
        finally:
            cursor.close()
            cnx.close()

        return result
