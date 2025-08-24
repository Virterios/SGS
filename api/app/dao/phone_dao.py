from typing import List, Dict, Any, Optional
import logging
from .base_dao import BaseDAO
from .database_connection import db_connection

logger = logging.getLogger(__name__)

class PhoneDAO(BaseDAO):
    """
    Data Access Object para a tabela phone
    Implementa operações específicas para telefones além das operações CRUD básicas
    """
    
    def __init__(self):
        super().__init__(db_connection)
    
    def get_table_name(self) -> str:
        """Retorna o nome da tabela"""
        return "phone"
    
    def get_primary_key(self) -> str:
        """Retorna o nome da chave primária"""
        return "phone_code"
    
    def find_by_number(self, number: str) -> Optional[Dict[str, Any]]:
        """
        Busca um telefone pelo número
        
        Args:
            number: Número do telefone
            
        Returns:
            Dicionário com os dados do telefone ou None se não encontrado
        """
        try:
            query = "SELECT * FROM phone WHERE number = %s"
            
            with self.db_connection.get_cursor() as cursor:
                cursor.execute(query, (number,))
                result = cursor.fetchone()
                
                if result:
                    logger.info(f"Telefone encontrado pelo número: {number}")
                    return dict(result)
                    
        except Exception as e:
            logger.error(f"Erro ao buscar telefone por número {number}: {e}")
            raise
        
        return None
    
    def search_by_number_pattern(self, pattern: str) -> List[Dict[str, Any]]:
        """
        Busca telefones por padrão no número
        
        Args:
            pattern: Padrão para busca no número
            
        Returns:
            Lista de telefones que correspondem ao padrão
        """
        try:
            query = "SELECT * FROM phone WHERE number ILIKE %s ORDER BY number"
            pattern = f"%{pattern}%"
            
            with self.db_connection.get_cursor() as cursor:
                cursor.execute(query, (pattern,))
                results = cursor.fetchall()
                
                phones = [dict(row) for row in results]
                logger.info(f"Encontrados {len(phones)} telefones com padrão: {pattern}")
                return phones
                
        except Exception as e:
            logger.error(f"Erro ao buscar telefones por padrão {pattern}: {e}")
            raise
    
    def number_exists(self, number: str, exclude_phone_id: Optional[int] = None) -> bool:
        """
        Verifica se um número já está em uso
        
        Args:
            number: Número a ser verificado
            exclude_phone_id: ID do telefone a ser excluído da verificação
            
        Returns:
            True se o número já existe, False caso contrário
        """
        try:
            if exclude_phone_id:
                query = "SELECT 1 FROM phone WHERE number = %s AND phone_code != %s LIMIT 1"
                params = (number, exclude_phone_id)
            else:
                query = "SELECT 1 FROM phone WHERE number = %s LIMIT 1"
                params = (number,)
            
            with self.db_connection.get_cursor() as cursor:
                cursor.execute(query, params)
                result = cursor.fetchone()
                
                return result is not None
                
        except Exception as e:
            logger.error(f"Erro ao verificar existência do número {number}: {e}")
            raise
    
    def get_phones_with_users(self) -> List[Dict[str, Any]]:
        """
        Busca telefones com os usuários que os utilizam
        
        Returns:
            Lista de telefones com informações dos usuários
        """
        try:
            query = """
                SELECT 
                    p.phone_code,
                    p.number,
                    u.user_code,
                    u.fullname,
                    u.email
                FROM phone p
                LEFT JOIN users u ON p.phone_code = u.phone_code
                ORDER BY p.phone_code
            """
            
            with self.db_connection.get_cursor() as cursor:
                cursor.execute(query)
                results = cursor.fetchall()
                
                phones = [dict(row) for row in results]
                logger.info(f"Encontrados {len(phones)} telefones com usuários")
                return phones
                
        except Exception as e:
            logger.error(f"Erro ao buscar telefones com usuários: {e}")
            raise
    
    def get_unused_phones(self) -> List[Dict[str, Any]]:
        """
        Busca telefones que não estão sendo usados por nenhum usuário
        
        Returns:
            Lista de telefones não utilizados
        """
        try:
            query = """
                SELECT p.*
                FROM phone p
                LEFT JOIN users u ON p.phone_code = u.phone_code
                WHERE u.phone_code IS NULL
                ORDER BY p.phone_code
            """
            
            with self.db_connection.get_cursor() as cursor:
                cursor.execute(query)
                results = cursor.fetchall()
                
                phones = [dict(row) for row in results]
                logger.info(f"Encontrados {len(phones)} telefones não utilizados")
                return phones
                
        except Exception as e:
            logger.error(f"Erro ao buscar telefones não utilizados: {e}")
            raise

# Instância global do PhoneDAO
phone_dao = PhoneDAO()
