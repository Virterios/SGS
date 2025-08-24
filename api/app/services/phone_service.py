from typing import List, Optional, Dict, Any
import logging
from app.dao.phone_dao import phone_dao
from app.entities.phone_entity import Phone

logger = logging.getLogger(__name__)

class PhoneService:
    """
    Serviço para gerenciamento de telefones
    Contém a lógica de negócio e utiliza a camada DAO para persistência
    """
    
    def __init__(self):
        self.phone_dao = phone_dao
    
    def create_phone(self, phone_data: Dict[str, Any]) -> Optional[Phone]:
        """
        Cria um novo telefone
        
        Args:
            phone_data: Dados do telefone
            
        Returns:
            Telefone criado ou None em caso de erro
        """
        try:
            # Cria entidade Phone a partir dos dados
            phone = Phone.from_dict(phone_data)
            
            # Valida dados
            if not phone.is_valid_for_creation():
                raise ValueError("Dados insuficientes para criação do telefone")
            
            # Verifica se número já existe
            if phone.number and self.phone_dao.number_exists(phone.number):
                raise ValueError(f"Número {phone.number} já está em uso")
            
            # Cria telefone no banco
            created_id = self.phone_dao.create(phone.to_dict_for_create())
            
            if created_id:
                # Busca o telefone criado
                created_phone_data = self.phone_dao.find_by_id(created_id)
                if created_phone_data:
                    created_phone = Phone.from_dict(created_phone_data)
                    logger.info(f"Telefone criado com sucesso: {created_phone}")
                    return created_phone
            
        except Exception as e:
            logger.error(f"Erro ao criar telefone: {e}")
            raise
        
        return None
    
    def get_phone_by_id(self, phone_id: int) -> Optional[Phone]:
        """
        Busca telefone por ID
        
        Args:
            phone_id: ID do telefone
            
        Returns:
            Telefone encontrado ou None
        """
        try:
            phone_data = self.phone_dao.find_by_id(phone_id)
            if phone_data:
                return Phone.from_dict(phone_data)
                
        except Exception as e:
            logger.error(f"Erro ao buscar telefone {phone_id}: {e}")
            raise
        
        return None
    
    def get_phone_by_number(self, number: str) -> Optional[Phone]:
        """
        Busca telefone por número
        
        Args:
            number: Número do telefone
            
        Returns:
            Telefone encontrado ou None
        """
        try:
            phone_data = self.phone_dao.find_by_number(number)
            if phone_data:
                return Phone.from_dict(phone_data)
                
        except Exception as e:
            logger.error(f"Erro ao buscar telefone por número {number}: {e}")
            raise
        
        return None
    
    def get_all_phones(self, limit: Optional[int] = None, offset: Optional[int] = None) -> List[Phone]:
        """
        Busca todos os telefones
        
        Args:
            limit: Limite de telefones
            offset: Offset para paginação
            
        Returns:
            Lista de telefones
        """
        try:
            phones_data = self.phone_dao.find_all(limit, offset)
            return [Phone.from_dict(phone_data) for phone_data in phones_data]
            
        except Exception as e:
            logger.error(f"Erro ao buscar telefones: {e}")
            raise
    
    def update_phone(self, phone_id: int, update_data: Dict[str, Any]) -> Optional[Phone]:
        """
        Atualiza um telefone existente
        
        Args:
            phone_id: ID do telefone
            update_data: Dados para atualização
            
        Returns:
            Telefone atualizado ou None
        """
        try:
            # Verifica se telefone existe
            if not self.phone_dao.exists(phone_id):
                raise ValueError(f"Telefone com ID {phone_id} não encontrado")
            
            # Cria entidade para validação
            phone = Phone.from_dict(update_data)
            
            # Verifica se número já existe (excluindo o telefone atual)
            if phone.number and self.phone_dao.number_exists(phone.number, phone_id):
                raise ValueError(f"Número {phone.number} já está em uso")
            
            # Atualiza telefone
            success = self.phone_dao.update(phone_id, phone.to_dict_for_update())
            
            if success:
                # Retorna telefone atualizado
                return self.get_phone_by_id(phone_id)
            
        except Exception as e:
            logger.error(f"Erro ao atualizar telefone {phone_id}: {e}")
            raise
        
        return None
    
    def delete_phone(self, phone_id: int) -> bool:
        """
        Remove um telefone
        
        Args:
            phone_id: ID do telefone
            
        Returns:
            True se removido com sucesso
        """
        try:
            # Verifica se telefone existe
            if not self.phone_dao.exists(phone_id):
                raise ValueError(f"Telefone com ID {phone_id} não encontrado")
            
            return self.phone_dao.delete(phone_id)
            
        except Exception as e:
            logger.error(f"Erro ao remover telefone {phone_id}: {e}")
            raise
    
    def search_phones_by_number(self, pattern: str) -> List[Phone]:
        """
        Busca telefones por padrão no número
        
        Args:
            pattern: Padrão para busca
            
        Returns:
            Lista de telefones encontrados
        """
        try:
            phones_data = self.phone_dao.search_by_number_pattern(pattern)
            return [Phone.from_dict(phone_data) for phone_data in phones_data]
            
        except Exception as e:
            logger.error(f"Erro ao buscar telefones por padrão {pattern}: {e}")
            raise
    
    def get_phones_with_users(self) -> List[Dict[str, Any]]:
        """
        Busca telefones com informações dos usuários
        
        Returns:
            Lista de telefones com dados dos usuários
        """
        try:
            return self.phone_dao.get_phones_with_users()
            
        except Exception as e:
            logger.error(f"Erro ao buscar telefones com usuários: {e}")
            raise
    
    def get_unused_phones(self) -> List[Phone]:
        """
        Busca telefones não utilizados por usuários
        
        Returns:
            Lista de telefones não utilizados
        """
        try:
            phones_data = self.phone_dao.get_unused_phones()
            return [Phone.from_dict(phone_data) for phone_data in phones_data]
            
        except Exception as e:
            logger.error(f"Erro ao buscar telefones não utilizados: {e}")
            raise
    
    def get_phone_count(self) -> int:
        """
        Obtém o total de telefones cadastrados
        
        Returns:
            Número total de telefones
        """
        try:
            return self.phone_dao.count()
            
        except Exception as e:
            logger.error(f"Erro ao contar telefones: {e}")
            raise

# Instância global do serviço
phone_service = PhoneService()
