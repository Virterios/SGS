from dataclasses import dataclass
from typing import Optional, Dict, Any

@dataclass
class Country:
    """
    Entidade Country - representa um país do sistema
    """
    country_code: Optional[int] = None
    country: Optional[str] = None
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'Country':
        """
        Cria uma instância de Country a partir de um dicionário
        
        Args:
            data: Dicionário com os dados do país
            
        Returns:
            Instância de Country
        """
        return cls(
            country_code=data.get('country_code'),
            country=data.get('country')
        )
    
    def to_dict(self) -> Dict[str, Any]:
        """
        Converte a entidade para dicionário
        
        Returns:
            Dicionário com os dados do país
        """
        return {
            'country_code': self.country_code,
            'country': self.country
        }
    
    def to_dict_for_create(self) -> Dict[str, Any]:
        """
        Converte para dicionário removendo campos que não devem ser enviados na criação
        
        Returns:
            Dicionário preparado para criação
        """
        return {
            'country': self.country
        }
    
    def to_dict_for_update(self) -> Dict[str, Any]:
        """
        Converte para dicionário removendo campos que não devem ser enviados na atualização
        
        Returns:
            Dicionário preparado para atualização
        """
        data = {}
        if self.country is not None:
            data['country'] = self.country
        return data
    
    def is_valid_for_creation(self) -> bool:
        """
        Valida se os dados são suficientes para criação
        
        Returns:
            True se válido para criação, False caso contrário
        """
        return self.country is not None and len(self.country.strip()) > 0
    
    def __str__(self) -> str:
        """Representação string do país"""
        return f"Country(code={self.country_code}, country='{self.country}')"
    
    def __repr__(self) -> str:
        """Representação para debug"""
        return self.__str__()
