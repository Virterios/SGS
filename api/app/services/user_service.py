from typing import List, Optional, Dict, Any
import logging
from app.dao.user_dao import user_dao
from app.entities.user_entity import User

logger = logging.getLogger(__name__)

class UserService:
    """
    Serviço para gerenciamento de usuários
    Contém a lógica de negócio e utiliza a camada DAO para persistência
    """
    
    def __init__(self):
        self.user_dao = user_dao
    
    def create_user(self, user_data: Dict[str, Any]) -> Optional[User]:
        """
        Cria um novo usuário
        
        Args:
            user_data: Dados do usuário
            
        Returns:
            Usuário criado ou None em caso de erro
        """
        try:
            # Cria entidade User a partir dos dados
            user = User.from_dict(user_data)
            
            # Valida dados
            if not user.is_valid_for_creation():
                raise ValueError("Dados insuficientes para criação do usuário")
            
            if not user.is_valid_email():
                raise ValueError("Email possui formato inválido")
            
            # Verifica se email já existe
            if user.email and self.user_dao.email_exists(user.email):
                raise ValueError(f"Email {user.email} já está em uso")
            
            # Cria usuário no banco
            created_id = self.user_dao.create(user.to_dict_for_create())
            
            if created_id:
                # Busca o usuário criado
                created_user_data = self.user_dao.find_by_id(created_id)
                if created_user_data:
                    created_user = User.from_dict(created_user_data)
                    logger.info(f"Usuário criado com sucesso: {created_user}")
                    return created_user
            
        except Exception as e:
            logger.error(f"Erro ao criar usuário: {e}")
            raise
        
        return None
    
    def get_user_by_id(self, user_id: int, include_phone_details: bool = False) -> Optional[User]:
        """
        Busca usuário por ID
        
        Args:
            user_id: ID do usuário
            include_phone_details: Se deve incluir detalhes do telefone
            
        Returns:
            Usuário encontrado ou None
        """
        try:
            if include_phone_details:
                user_data = self.user_dao.get_user_with_phone_details(user_id)
            else:
                user_data = self.user_dao.find_by_id(user_id)
            
            if user_data:
                return User.from_dict(user_data)
                
        except Exception as e:
            logger.error(f"Erro ao buscar usuário {user_id}: {e}")
            raise
        
        return None
    
    def get_user_by_email(self, email: str) -> Optional[User]:
        """
        Busca usuário por email
        
        Args:
            email: Email do usuário
            
        Returns:
            Usuário encontrado ou None
        """
        try:
            user_data = self.user_dao.find_by_email(email)
            if user_data:
                return User.from_dict(user_data)
                
        except Exception as e:
            logger.error(f"Erro ao buscar usuário por email {email}: {e}")
            raise
        
        return None
    
    def get_all_users(self, limit: Optional[int] = None, offset: Optional[int] = None,
                     include_phone_details: bool = False) -> List[User]:
        """
        Busca todos os usuários
        
        Args:
            limit: Limite de usuários
            offset: Offset para paginação
            include_phone_details: Se deve incluir detalhes do telefone
            
        Returns:
            Lista de usuários
        """
        try:
            if include_phone_details:
                users_data = self.user_dao.get_users_with_phone_details()
                # Aplica paginação manualmente se necessário
                if limit or offset:
                    start = offset or 0
                    end = start + limit if limit else None
                    users_data = users_data[start:end]
            else:
                users_data = self.user_dao.find_all(limit, offset)
            
            return [User.from_dict(user_data) for user_data in users_data]
            
        except Exception as e:
            logger.error(f"Erro ao buscar usuários: {e}")
            raise
    
    def update_user(self, user_id: int, update_data: Dict[str, Any]) -> Optional[User]:
        """
        Atualiza um usuário existente
        
        Args:
            user_id: ID do usuário
            update_data: Dados para atualização
            
        Returns:
            Usuário atualizado ou None
        """
        try:
            # Verifica se usuário existe
            if not self.user_dao.exists(user_id):
                raise ValueError(f"Usuário com ID {user_id} não encontrado")
            
            # Cria entidade para validação
            user = User.from_dict(update_data)
            
            # Valida email se fornecido
            if user.email and not user.is_valid_email():
                raise ValueError("Email possui formato inválido")
            
            # Verifica se email já existe (excluindo o usuário atual)
            if user.email and self.user_dao.email_exists(user.email, user_id):
                raise ValueError(f"Email {user.email} já está em uso")
            
            # Atualiza usuário
            success = self.user_dao.update(user_id, user.to_dict_for_update())
            
            if success:
                # Retorna usuário atualizado
                return self.get_user_by_id(user_id)
            
        except Exception as e:
            logger.error(f"Erro ao atualizar usuário {user_id}: {e}")
            raise
        
        return None
    
    def delete_user(self, user_id: int) -> bool:
        """
        Remove um usuário
        
        Args:
            user_id: ID do usuário
            
        Returns:
            True se removido com sucesso
        """
        try:
            # Verifica se usuário existe
            if not self.user_dao.exists(user_id):
                raise ValueError(f"Usuário com ID {user_id} não encontrado")
            
            return self.user_dao.delete(user_id)
            
        except Exception as e:
            logger.error(f"Erro ao remover usuário {user_id}: {e}")
            raise
    
    def search_users_by_name(self, name_pattern: str) -> List[User]:
        """
        Busca usuários por padrão no nome
        
        Args:
            name_pattern: Padrão para busca
            
        Returns:
            Lista de usuários encontrados
        """
        try:
            users_data = self.user_dao.search_by_name(name_pattern)
            return [User.from_dict(user_data) for user_data in users_data]
            
        except Exception as e:
            logger.error(f"Erro ao buscar usuários por nome {name_pattern}: {e}")
            raise
    
    def get_users_by_phone_code(self, phone_code: int) -> List[User]:
        """
        Busca usuários por código de telefone
        
        Args:
            phone_code: Código do telefone
            
        Returns:
            Lista de usuários com o código especificado
        """
        try:
            users_data = self.user_dao.find_by_phone_code(phone_code)
            return [User.from_dict(user_data) for user_data in users_data]
            
        except Exception as e:
            logger.error(f"Erro ao buscar usuários por phone_code {phone_code}: {e}")
            raise
    
    def get_users_without_phone(self) -> List[User]:
        """
        Busca usuários sem telefone cadastrado
        
        Returns:
            Lista de usuários sem telefone
        """
        try:
            users_data = self.user_dao.get_users_without_phone()
            return [User.from_dict(user_data) for user_data in users_data]
            
        except Exception as e:
            logger.error(f"Erro ao buscar usuários sem telefone: {e}")
            raise
    
    def update_user_phone(self, user_id: int, phone_code: Optional[int]) -> bool:
        """
        Atualiza o telefone de um usuário
        
        Args:
            user_id: ID do usuário
            phone_code: Novo código do telefone ou None para remover
            
        Returns:
            True se atualizado com sucesso
        """
        try:
            # Verifica se usuário existe
            if not self.user_dao.exists(user_id):
                raise ValueError(f"Usuário com ID {user_id} não encontrado")
            
            return self.user_dao.update_phone(user_id, phone_code)
            
        except Exception as e:
            logger.error(f"Erro ao atualizar telefone do usuário {user_id}: {e}")
            raise
    
    def get_user_count(self) -> int:
        """
        Obtém o total de usuários cadastrados
        
        Returns:
            Número total de usuários
        """
        try:
            return self.user_dao.count()
            
        except Exception as e:
            logger.error(f"Erro ao contar usuários: {e}")
            raise
    
    def create_users_bulk(self, users_data: List[Dict[str, Any]]) -> List[User]:
        """
        Cria múltiplos usuários em lote
        
        Args:
            users_data: Lista de dados dos usuários
            
        Returns:
            Lista de usuários criados
        """
        try:
            # Valida todos os usuários antes de criar
            users = []
            for user_data in users_data:
                user = User.from_dict(user_data)
                
                if not user.is_valid_for_creation():
                    raise ValueError(f"Dados inválidos para usuário: {user_data}")
                
                if not user.is_valid_email():
                    raise ValueError(f"Email inválido para usuário: {user.email}")
                
                # Verifica emails duplicados
                if user.email and self.user_dao.email_exists(user.email):
                    raise ValueError(f"Email {user.email} já está em uso")
                
                users.append(user)
            
            # Prepara dados para criação
            create_data = [user.to_dict_for_create() for user in users]
            
            # Cria usuários em lote
            created_ids = self.user_dao.bulk_create(create_data)
            
            # Busca usuários criados
            created_users = []
            for user_id in created_ids:
                user_data = self.user_dao.find_by_id(user_id)
                if user_data:
                    created_users.append(User.from_dict(user_data))
            
            logger.info(f"Criados {len(created_users)} usuários em lote")
            return created_users
            
        except Exception as e:
            logger.error(f"Erro ao criar usuários em lote: {e}")
            raise

# Instância global do serviço
user_service = UserService()
