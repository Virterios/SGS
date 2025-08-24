from dataclasses import dataclass
from typing import Optional, Dict, Any

@dataclass
class Branch:
    """
    Entidade Branch - representa uma filial do sistema
    """
    branch_code: Optional[int] = None
    branch: Optional[str] = None
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'Branch':
        """
        Cria uma instância de Branch a partir de um dicionário
        
        Args:
            data: Dicionário com os dados da filial
            
        Returns:
            Instância de Branch
        """
        return cls(
            branch_code=data.get('branch_code'),
            branch=data.get('branch')
        )
    
    def to_dict(self) -> Dict[str, Any]:
        """
        Converte a entidade para dicionário
        
        Returns:
            Dicionário com os dados da filial
        """
        return {
            'branch_code': self.branch_code,
            'branch': self.branch
        }
    
    def to_dict_for_create(self) -> Dict[str, Any]:
        """
        Converte para dicionário removendo campos que não devem ser enviados na criação
        
        Returns:
            Dicionário preparado para criação
        """
        return {
            'branch': self.branch
        }
    
    def to_dict_for_update(self) -> Dict[str, Any]:
        """
        Converte para dicionário removendo campos que não devem ser enviados na atualização
        
        Returns:
            Dicionário preparado para atualização
        """
        data = {}
        if self.branch is not None:
            data['branch'] = self.branch
        return data
    
    def is_valid_for_creation(self) -> bool:
        """
        Valida se os dados são suficientes para criação
        
        Returns:
            True se válido para criação, False caso contrário
        """
        return self.branch is not None and len(self.branch.strip()) > 0
    
    def __str__(self) -> str:
        """Representação string da filial"""
        return f"Branch(code={self.branch_code}, branch='{self.branch}')"
    
    def __repr__(self) -> str:
        """Representação para debug"""
        return self.__str__()
