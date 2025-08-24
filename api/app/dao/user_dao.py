from typing import List, Dict, Any, Optional
import logging
from .base_dao import BaseDAO
from .database_connection import db_connection

logger = logging.getLogger(__name__)

class UserDAO(BaseDAO):
    """
    Data Access Object para a tabela users
    Implementa operações específicas para usuários além das operações CRUD básicas
    """
    
    def __init__(self):
        super().__init__(db_connection)
    
    def get_table_name(self) -> str:
        """Retorna o nome da tabela"""
        return "users"
    
    def get_primary_key(self) -> str:
        """Retorna o nome da chave primária"""
        return "user_code"
    
    def find_by_email(self, email: str) -> Optional[Dict[str, Any]]:
        """
        Busca um usuário pelo email
        
        Args:
            email: Email do usuário
            
        Returns:
            Dicionário com os dados do usuário ou None se não encontrado
        """
        try:
            query = "SELECT * FROM users WHERE email = %s"
            
            with self.db_connection.get_cursor() as cursor:
                cursor.execute(query, (email,))
                result = cursor.fetchone()
                
                if result:
                    logger.info(f"Usuário encontrado pelo email: {email}")
                    return dict(result)
                    
        except Exception as e:
            logger.error(f"Erro ao buscar usuário por email {email}: {e}")
            raise
        
        return None
    
    def find_by_phone_code(self, phone_code: int) -> List[Dict[str, Any]]:
        """
        Busca usuários pelo código do telefone
        
        Args:
            phone_code: Código do telefone
            
        Returns:
            Lista de usuários com o código de telefone especificado
        """
        try:
            query = "SELECT * FROM users WHERE phone_code = %s"
            
            with self.db_connection.get_cursor() as cursor:
                cursor.execute(query, (phone_code,))
                results = cursor.fetchall()
                
                users = [dict(row) for row in results]
                logger.info(f"Encontrados {len(users)} usuários com phone_code: {phone_code}")
                return users
                
        except Exception as e:
            logger.error(f"Erro ao buscar usuários por phone_code {phone_code}: {e}")
            raise
    
    def search_by_name(self, name_pattern: str) -> List[Dict[str, Any]]:
        """
        Busca usuários por padrão no nome (busca parcial)
        
        Args:
            name_pattern: Padrão para busca no nome
            
        Returns:
            Lista de usuários que correspondem ao padrão
        """
        try:
            query = "SELECT * FROM users WHERE fullname ILIKE %s ORDER BY fullname"
            pattern = f"%{name_pattern}%"
            
            with self.db_connection.get_cursor() as cursor:
                cursor.execute(query, (pattern,))
                results = cursor.fetchall()
                
                users = [dict(row) for row in results]
                logger.info(f"Encontrados {len(users)} usuários com padrão de nome: {name_pattern}")
                return users
                
        except Exception as e:
            logger.error(f"Erro ao buscar usuários por nome {name_pattern}: {e}")
            raise
    
    def get_users_with_phone_details(self) -> List[Dict[str, Any]]:
        """
        Busca todos os usuários com detalhes do telefone (JOIN com tabela phone)
        
        Returns:
            Lista de usuários com informações do telefone
        """
        try:
            query = """
                SELECT 
                    u.user_code,
                    u.fullname,
                    u.email,
                    p.number as phone_number
                FROM users u
                LEFT JOIN phone p ON u.phone_code = p.phone_code
                ORDER BY u.user_code
            """
            
            with self.db_connection.get_cursor() as cursor:
                cursor.execute(query)
                results = cursor.fetchall()
                
                users = [dict(row) for row in results]
                logger.info(f"Encontrados {len(users)} usuários com detalhes do telefone")
                return users
                
        except Exception as e:
            logger.error(f"Erro ao buscar usuários com detalhes do telefone: {e}")
            raise
    
    def get_user_with_phone_details(self, user_id: int) -> Optional[Dict[str, Any]]:
        """
        Busca um usuário específico com detalhes do telefone
        
        Args:
            user_id: ID do usuário
            
        Returns:
            Dicionário com dados do usuário e telefone ou None se não encontrado
        """
        try:
            query = """
                SELECT 
                    u.user_code,
                    u.fullname,
                    u.email,
                    u.phone_code,
                    p.number as phone_number,
                    p.country as ,
                    p.type as phone_type
                FROM users u
                LEFT JOIN phone p ON u.phone_code = p.phone_code
                WHERE u.user_code = %s
            """
            
            with self.db_connection.get_cursor() as cursor:
                cursor.execute(query, (user_id,))
                result = cursor.fetchone()
                
                if result:
                    user_data = dict(result)
                    logger.info(f"Usuário {user_id} encontrado com detalhes do telefone")
                    return user_data
                    
        except Exception as e:
            logger.error(f"Erro ao buscar usuário {user_id} com detalhes do telefone: {e}")
            raise
        
        return None
    
    def email_exists(self, email: str, exclude_user_id: Optional[int] = None) -> bool:
        """
        Verifica se um email já está em uso
        
        Args:
            email: Email a ser verificado
            exclude_user_id: ID do usuário a ser excluído da verificação (útil para updates)
            
        Returns:
            True se o email já existe, False caso contrário
        """
        try:
            if exclude_user_id:
                query = "SELECT 1 FROM users WHERE email = %s AND user_code != %s LIMIT 1"
                params = (email, exclude_user_id)
            else:
                query = "SELECT 1 FROM users WHERE email = %s LIMIT 1"
                params = (email,)
            
            with self.db_connection.get_cursor() as cursor:
                cursor.execute(query, params)
                result = cursor.fetchone()
                
                return result is not None
                
        except Exception as e:
            logger.error(f"Erro ao verificar existência do email {email}: {e}")
            raise
    
    def get_users_without_phone(self) -> List[Dict[str, Any]]:
        """
        Busca usuários que não possuem telefone cadastrado
        
        Returns:
            Lista de usuários sem telefone
        """
        try:
            query = "SELECT * FROM users WHERE phone_code IS NULL ORDER BY user_code"
            
            with self.db_connection.get_cursor() as cursor:
                cursor.execute(query)
                results = cursor.fetchall()
                
                users = [dict(row) for row in results]
                logger.info(f"Encontrados {len(users)} usuários sem telefone cadastrado")
                return users
                
        except Exception as e:
            logger.error(f"Erro ao buscar usuários sem telefone: {e}")
            raise
    
    def update_phone(self, user_id: int, phone_code: Optional[int]) -> bool:
        """
        Atualiza apenas o telefone de um usuário
        
        Args:
            user_id: ID do usuário
            phone_code: Novo código do telefone ou None para remover
            
        Returns:
            True se foi atualizado com sucesso, False caso contrário
        """
        try:
            query = "UPDATE users SET phone_code = %s WHERE user_code = %s"
            
            with self.db_connection.get_cursor() as cursor:
                cursor.execute(query, (phone_code, user_id))
                updated = cursor.rowcount > 0
                
                if updated:
                    logger.info(f"Telefone do usuário {user_id} atualizado para {phone_code}")
                
                return updated
                
        except Exception as e:
            logger.error(f"Erro ao atualizar telefone do usuário {user_id}: {e}")
            raise
    
    def bulk_create(self, users_data: List[Dict[str, Any]]) -> List[int]:
        """
        Cria múltiplos usuários em uma única transação
        
        Args:
            users_data: Lista de dicionários com dados dos usuários
            
        Returns:
            Lista com os IDs dos usuários criados
        """
        if not users_data:
            return []
        
        try:
            created_ids = []
            
            with self.db_connection.get_connection() as connection:
                cursor = connection.cursor()
                
                for user_data in users_data:
                    # Remove user_code se estiver presente
                    data_copy = user_data.copy()
                    if 'user_code' in data_copy:
                        data_copy.pop('user_code')
                    
                    columns = list(data_copy.keys())
                    placeholders = ['%s'] * len(columns)
                    values = list(data_copy.values())
                    
                    query = f"""
                        INSERT INTO users ({', '.join(columns)})
                        VALUES ({', '.join(placeholders)})
                        RETURNING user_code
                    """
                    
                    cursor.execute(query, values)
                    result = cursor.fetchone()
                    
                    if result:
                        created_ids.append(result['user_code'])
                
                connection.commit()
                cursor.close()
                
                logger.info(f"Criados {len(created_ids)} usuários em lote")
                return created_ids
                
        except Exception as e:
            logger.error(f"Erro ao criar usuários em lote: {e}")
            raise

# Instância global do UserDAO
user_dao = UserDAO()
