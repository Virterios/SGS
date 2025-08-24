from dataclasses import dataclass
from typing import Optional, Dict, Any, List

@dataclass
class Company:
    """
    Entidade Company - representa uma empresa do sistema
    """
    company_code: Optional[int] = None
    name: Optional[str] = None
    
    # Campos adicionais para relacionamentos (quando necessário)
    users: Optional[List[Dict]] = None
    branches: Optional[List[Dict]] = None
    addresses: Optional[List[Dict]] = None
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'Company':
        """
        Cria uma instância de Company a partir de um dicionário
        
        Args:
            data: Dicionário com os dados da empresa
            
        Returns:
            Instância de Company
        """
        return cls(
            company_code=data.get('company_code'),
            name=data.get('name'),
            users=data.get('users'),
            branches=data.get('branches'),
            addresses=data.get('addresses')
        )
    
    def to_dict(self, include_relationships: bool = False) -> Dict[str, Any]:
        """
        Converte a entidade para dicionário
        
        Args:
            include_relationships: Se deve incluir relacionamentos
            
        Returns:
            Dicionário com os dados da empresa
        """
        data = {
            'company_code': self.company_code,
            'name': self.name
        }
        
        if include_relationships:
            data.update({
                'users': self.users or [],
                'branches': self.branches or [],
                'addresses': self.addresses or []
            })
        
        return data
    
    def to_dict_for_create(self) -> Dict[str, Any]:
        """
        Converte para dicionário removendo campos que não devem ser enviados na criação
        
        Returns:
            Dicionário preparado para criação
        """
        return {
            'name': self.name
        }
    
    def to_dict_for_update(self) -> Dict[str, Any]:
        """
        Converte para dicionário removendo campos que não devem ser enviados na atualização
        
        Returns:
            Dicionário preparado para atualização
        """
        data = {}
        if self.name is not None:
            data['name'] = self.name
        return data
    
    def is_valid_for_creation(self) -> bool:
        """
        Valida se os dados são suficientes para criação
        
        Returns:
            True se válido para criação, False caso contrário
        """
        return self.name is not None and len(self.name.strip()) > 0
    
    def __str__(self) -> str:
        """Representação string da empresa"""
        return f"Company(code={self.company_code}, name='{self.name}')"
    
    def __repr__(self) -> str:
        """Representação para debug"""
        return self.__str__()
