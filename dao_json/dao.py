from abc import ABC, abstractmethod
#uuvvyvvgg
class DAO(ABC):
    def __init__(self, arquivo):
        self.__arquivo = arquivo
        self.__objetos = []
        self.__abrir()

    def inserir(self, obj):
        # gerar um novo id com o maior valor existente mais um
        id = 0
        if len(self._objetos) > 0:
            for aux in self._objetos:
                if aux.get_id() > id: id = aux.get_id()
        obj.set_id(id + 1)
        self._objetos.append(obj)
        self._salvar()
    
    def listar(self):                
        return self._objetos
    
    def listar_id(self, id):
        for obj in self._objetos:
            if obj.get_id() == id: return obj
        return None
    
    def atualizar(self, obj):
        aux = self.listar_id(obj.get_id())
        if aux != None:
            self._objetos.remove(aux)
            self._objetos.append(obj)
            self._salvar()
    
    def excluir(self, id):
        aux = self.listar_id(id)
        if aux != None:
            self._objetos.remove(aux)
            self._salvar()

    @abstractmethod
    def __abrir(self):
        pass

    @abstractmethod
    def __salvar(self):
        pass