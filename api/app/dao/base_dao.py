from abc import ABC, abstractmethod
from typing import List, Dict, Any, Optional
import logging

logger = logging.getLogger(__name__)

class BaseDAO(ABC):
    """
    Classe base abstrata para Data Access Objects
    Define operações CRUD básicas que devem ser implementadas pelas classes filhas
    """
    
    def __init__(self, db_connection):
        """
        Inicializa o DAO com uma conexão de banco de dados
        
        Args:
            db_connection: Instância de DatabaseConnection
        """
        self.db_connection = db_connection
    
    @abstractmethod
    def get_table_name(self) -> str:
        """Retorna o nome da tabela associada ao DAO"""
        pass
    
    @abstractmethod
    def get_primary_key(self) -> str:
        """Retorna o nome da chave primária da tabela"""
        pass
    
    def create(self, data: Dict[str, Any]) -> Optional[int]:
        """
        Insere um novo registro na tabela
        
        Args:
            data: Dicionário com os dados a serem inseridos
            
        Returns:
            ID do registro inserido ou None em caso de erro
        """
        try:
            # Remove a chave primária dos dados se estiver presente
            pk = self.get_primary_key()
            data_copy = data.copy()
            if pk in data_copy:
                data_copy.pop(pk)
            
            if not data_copy:
                raise ValueError("Nenhum dado fornecido para inserção")
            
            columns = list(data_copy.keys())
            placeholders = ['%s'] * len(columns)
            values = list(data_copy.values())
            
            query = f"""
                INSERT INTO {self.get_table_name()} ({', '.join(columns)})
                VALUES ({', '.join(placeholders)})
                RETURNING {pk}
            """
            
            with self.db_connection.get_cursor() as cursor:
                cursor.execute(query, values)
                result = cursor.fetchone()
                
                if result:
                    created_id = result[pk]
                    logger.info(f"Registro criado com ID: {created_id}")
                    return created_id
                    
        except Exception as e:
            logger.error(f"Erro ao criar registro: {e}")
            raise
        
        return None
    
    def find_by_id(self, record_id: int) -> Optional[Dict[str, Any]]:
        """
        Busca um registro pela chave primária
        
        Args:
            record_id: ID do registro
            
        Returns:
            Dicionário com os dados do registro ou None se não encontrado
        """
        try:
            pk = self.get_primary_key()
            query = f"SELECT * FROM {self.get_table_name()} WHERE {pk} = %s"
            
            with self.db_connection.get_cursor() as cursor:
                cursor.execute(query, (record_id,))
                result = cursor.fetchone()
                
                if result:
                    return dict(result)
                    
        except Exception as e:
            logger.error(f"Erro ao buscar registro por ID {record_id}: {e}")
            raise
        
        return None
    
    def find_all(self, limit: Optional[int] = None, offset: Optional[int] = None) -> List[Dict[str, Any]]:
        """
        Busca todos os registros da tabela
        
        Args:
            limit: Limite de registros retornados
            offset: Offset para paginação
            
        Returns:
            Lista de dicionários com os registros
        """
        try:
            query = f"SELECT * FROM {self.get_table_name()}"
            params = []
            
            if limit is not None:
                query += " LIMIT %s"
                params.append(limit)
                
            if offset is not None:
                query += " OFFSET %s"
                params.append(offset)
            
            with self.db_connection.get_cursor() as cursor:
                cursor.execute(query, params)
                results = cursor.fetchall()
                
                return [dict(row) for row in results]
                
        except Exception as e:
            logger.error(f"Erro ao buscar todos os registros: {e}")
            raise
    
    def update(self, record_id: int, data: Dict[str, Any]) -> bool:
        """
        Atualiza um registro existente
        
        Args:
            record_id: ID do registro a ser atualizado
            data: Dicionário com os novos dados
            
        Returns:
            True se o registro foi atualizado, False caso contrário
        """
        try:
            # Remove a chave primária dos dados se estiver presente
            pk = self.get_primary_key()
            data_copy = data.copy()
            if pk in data_copy:
                data_copy.pop(pk)
            
            if not data_copy:
                raise ValueError("Nenhum dado fornecido para atualização")
            
            columns = list(data_copy.keys())
            values = list(data_copy.values())
            values.append(record_id)  # Adiciona o ID no final para a cláusula WHERE
            
            set_clause = ', '.join([f"{col} = %s" for col in columns])
            query = f"UPDATE {self.get_table_name()} SET {set_clause} WHERE {pk} = %s"
            
            with self.db_connection.get_cursor() as cursor:
                cursor.execute(query, values)
                updated = cursor.rowcount > 0
                
                if updated:
                    logger.info(f"Registro {record_id} atualizado com sucesso")
                
                return updated
                
        except Exception as e:
            logger.error(f"Erro ao atualizar registro {record_id}: {e}")
            raise
    
    def delete(self, record_id: int) -> bool:
        """
        Remove um registro da tabela
        
        Args:
            record_id: ID do registro a ser removido
            
        Returns:
            True se o registro foi removido, False caso contrário
        """
        try:
            pk = self.get_primary_key()
            query = f"DELETE FROM {self.get_table_name()} WHERE {pk} = %s"
            
            with self.db_connection.get_cursor() as cursor:
                cursor.execute(query, (record_id,))
                deleted = cursor.rowcount > 0
                
                if deleted:
                    logger.info(f"Registro {record_id} removido com sucesso")
                
                return deleted
                
        except Exception as e:
            logger.error(f"Erro ao remover registro {record_id}: {e}")
            raise
    
    def exists(self, record_id: int) -> bool:
        """
        Verifica se um registro existe
        
        Args:
            record_id: ID do registro
            
        Returns:
            True se o registro existe, False caso contrário
        """
        try:
            pk = self.get_primary_key()
            query = f"SELECT 1 FROM {self.get_table_name()} WHERE {pk} = %s LIMIT 1"
            
            with self.db_connection.get_cursor() as cursor:
                cursor.execute(query, (record_id,))
                result = cursor.fetchone()
                
                return result is not None
                
        except Exception as e:
            logger.error(f"Erro ao verificar existência do registro {record_id}: {e}")
            raise
    
    def count(self) -> int:
        """
        Conta o total de registros na tabela
        
        Returns:
            Número total de registros
        """
        try:
            query = f"SELECT COUNT(*) as total FROM {self.get_table_name()}"
            
            with self.db_connection.get_cursor() as cursor:
                cursor.execute(query)
                result = cursor.fetchone()
                
                return result['total'] if result else 0
                
        except Exception as e:
            logger.error(f"Erro ao contar registros: {e}")
            raise
