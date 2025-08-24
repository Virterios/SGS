from dataclasses import dataclass
from typing import Optional, Dict, Any

@dataclass
class AddressState:
    """
    Entidade AddressState - representa um estado do sistema
    """
    state_code: Optional[int] = None
    state: Optional[str] = None
    country_code: Optional[int] = None
    
    # Campos adicionais para relacionamentos (quando necessário)
    country_name: Optional[str] = None
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'AddressState':
        """
        Cria uma instância de AddressState a partir de um dicionário
        
        Args:
            data: Dicionário com os dados do estado
            
        Returns:
            Instância de AddressState
        """
        return cls(
            state_code=data.get('state_code'),
            state=data.get('state'),
            country_code=data.get('country_code'),
            country_name=data.get('country_name')
        )
    
    def to_dict(self, include_country: bool = False) -> Dict[str, Any]:
        """
        Converte a entidade para dicionário
        
        Args:
            include_country: Se deve incluir dados do país
            
        Returns:
            Dicionário com os dados do estado
        """
        data = {
            'state_code': self.state_code,
            'state': self.state,
            'country_code': self.country_code
        }
        
        if include_country and self.country_name:
            data['country_name'] = self.country_name
        
        return data
    
    def to_dict_for_create(self) -> Dict[str, Any]:
        """
        Converte para dicionário removendo campos que não devem ser enviados na criação
        
        Returns:
            Dicionário preparado para criação
        """
        return {
            'state': self.state,
            'country_code': self.country_code
        }
    
    def to_dict_for_update(self) -> Dict[str, Any]:
        """
        Converte para dicionário removendo campos que não devem ser enviados na atualização
        
        Returns:
            Dicionário preparado para atualização
        """
        data = {}
        if self.state is not None:
            data['state'] = self.state
        if self.country_code is not None:
            data['country_code'] = self.country_code
        return data
    
    def is_valid_for_creation(self) -> bool:
        """
        Valida se os dados são suficientes para criação
        
        Returns:
            True se válido para criação, False caso contrário
        """
        return (self.state is not None and len(self.state.strip()) > 0 and 
                self.country_code is not None)
    
    def __str__(self) -> str:
        """Representação string do estado"""
        return f"AddressState(code={self.state_code}, state='{self.state}', country_code={self.country_code})"
    
    def __repr__(self) -> str:
        """Representação para debug"""
        return self.__str__()
