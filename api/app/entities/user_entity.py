from dataclasses import dataclass
from typing import Optional, Dict, Any

@dataclass
class User:
    """
    Entidade User - representa um usuário do sistema
    Utiliza dataclass para simplicidade e imutabilidade relativa
    """
    user_code: Optional[int] = None
    fullname: Optional[str] = None
    email: Optional[str] = None
    phone_code: Optional[int] = None
    
    # Campos adicionais quando há JOIN com telefone
    phone_number: Optional[str] = None
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'User':
        """
        Cria uma instância de User a partir de um dicionário
        
        Args:
            data: Dicionário com os dados do usuário
            
        Returns:
            Instância de User
        """
        return cls(
            user_code=data.get('user_code'),
            fullname=data.get('fullname'),
            email=data.get('email'),
            phone_code=data.get('phone_code'),
            phone_number=data.get('phone_number'),
        )
    
    def to_dict(self, include_phone_details: bool = False) -> Dict[str, Any]:
        """
        Converte a entidade para dicionário
        
        Args:
            include_phone_details: Se deve incluir detalhes do telefone
            
        Returns:
            Dicionário com os dados do usuário
        """
        data = {
            'user_code': self.user_code,
            'fullname': self.fullname,
            'email': self.email,
            'phone_code': self.phone_code
        }
        
        if include_phone_details and self.phone_number:
            data.update({
                'phone_number': self.phone_number
            })
        
        return data
    
    def to_dict_for_create(self) -> Dict[str, Any]:
        """
        Converte para dicionário removendo campos que não devem ser enviados na criação
        
        Returns:
            Dicionário preparado para criação
        """
        return {
            'fullname': self.fullname,
            'email': self.email,
            'phone_code': self.phone_code
        }
    
    def to_dict_for_update(self) -> Dict[str, Any]:
        """
        Converte para dicionário removendo campos que não devem ser enviados na atualização
        
        Returns:
            Dicionário preparado para atualização
        """
        data = {}
        
        if self.fullname is not None:
            data['fullname'] = self.fullname
        if self.email is not None:
            data['email'] = self.email
        if self.phone_code is not None:
            data['phone_code'] = self.phone_code
            
        return data
    
    def is_valid_for_creation(self) -> bool:
        """
        Valida se os dados são suficientes para criação
        
        Returns:
            True se válido para criação, False caso contrário
        """
        # Pode personalizar as regras de validação conforme necessário
        return True  # Por enquanto, permite criação mesmo com dados opcionais
    
    def is_valid_email(self) -> bool:
        """
        Valida formato do email (validação básica)
        
        Returns:
            True se email é válido, False caso contrário
        """
        if not self.email:
            return True  # Email é opcional
        
        # Validação básica de email
        import re
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return re.match(pattern, self.email) is not None
    
    def __str__(self) -> str:
        """Representação string do usuário"""
        return f"User(code={self.user_code}, name='{self.fullname}', email='{self.email}')"
    
    def __repr__(self) -> str:
        """Representação para debug"""
        return self.__str__()
