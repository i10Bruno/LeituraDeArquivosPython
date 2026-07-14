from abc import ABC, abstracmethod

class AbstractDataSource(ABC):

    def __init__(self):
        pass
    


    @abstracmethod
    def start(self):

        raise NotImplementedError("Metodo n implementado")
    
    
    @abstracmethod

    def get_data(self):

        raise NotImplementedError("Metodo n implementado")


    
    @abstracmethod

    def transform_data_to_df(self):

        raise NotImplementedError("Metodo n implementado")


