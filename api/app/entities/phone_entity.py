from dataclasses import dataclass
from typing import Optional, Dict, Any

@dataclass
class Phone:
    """
    Entidade Phone - representa um telefone do sistema
    """
    phone_code: Optional[int] = None
    number: Optional[str] = None
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'Phone':
        """
        Cria uma instância de Phone a partir de um dicionário
        
        Args:
            data: Dicionário com os dados do telefone
            
        Returns:
            Instância de Phone
        """
        return cls(
            phone_code=data.get('phone_code'),
            number=data.get('number')
        )
    
    def to_dict(self) -> Dict[str, Any]:
        """
        Converte a entidade para dicionário
        
        Returns:
            Dicionário com os dados do telefone
        """
        return {
            'phone_code': self.phone_code,
            'number': self.number
        }
    
    def to_dict_for_create(self) -> Dict[str, Any]:
        """
        Converte para dicionário removendo campos que não devem ser enviados na criação
        
        Returns:
            Dicionário preparado para criação
        """
        return {
            'number': self.number
        }
    
    def to_dict_for_update(self) -> Dict[str, Any]:
        """
        Converte para dicionário removendo campos que não devem ser enviados na atualização
        
        Returns:
            Dicionário preparado para atualização
        """
        data = {}
        if self.number is not None:
            data['number'] = self.number
        return data
    
    def is_valid_for_creation(self) -> bool:
        """
        Valida se os dados são suficientes para criação
        
        Returns:
            True se válido para criação, False caso contrário
        """
        return self.number is not None and len(self.number.strip()) > 0
    
    def __str__(self) -> str:
        """Representação string do telefone"""
        return f"Phone(code={self.phone_code}, number='{self.number}')"
    
    def __repr__(self) -> str:
        """Representação para debug"""
        return self.__str__()
