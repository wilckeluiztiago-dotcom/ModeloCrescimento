
from .nova_serie_temporal_avancada import NovaSerieTemporalAvancada
from .otimizador_parametros import OtimizadorParametros

class PrevisorHibrido:
    """
    Fachada para uso do modelo avançado com otimização automática opcional.
    """
    
    def __init__(self, dados, auto_otimizar=True):
        self.dados = dados
        self.auto_otimizar = auto_otimizar
        self.modelo = None
        
    def treinar(self):
        if self.auto_otimizar:
            otimizador = OtimizadorParametros(self.dados)
            self.modelo, params = otimizador.otimizar()
        else:
            self.modelo = NovaSerieTemporalAvancada(self.dados)
            self.modelo.ajustar()
            
    def prever(self, passos=5):
        if self.modelo is None:
            self.treinar()
        return self.modelo.prever(passos)
