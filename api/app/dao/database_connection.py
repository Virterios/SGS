import psycopg2
from psycopg2.extras import RealDictCursor
import psycopg2.pool
from contextlib import contextmanager
from os import environ
from dotenv import load_dotenv
import logging

load_dotenv()

logger = logging.getLogger(__name__)

class DatabaseConnection:
    """
    Classe responsável por gerenciar conexões com o banco de dados PostgreSQL
    Utiliza pool de conexões para otimizar performance
    """
    
    def __init__(self):
        self.connection_pool = None
        self._create_connection_pool()
    
    def _create_connection_pool(self):
        """Cria o pool de conexões com o banco de dados"""
        try:
            database_url = environ.get('DATABASE_URL')
            if not database_url:
                raise ValueError("DATABASE_URL não está configurada nas variáveis de ambiente")
            
            # Cria o pool de conexões
            self.connection_pool = psycopg2.pool.SimpleConnectionPool(
                minconn=1,
                maxconn=10,
                dsn=database_url,
                cursor_factory=RealDictCursor
            )
            
            logger.info("Pool de conexões criado com sucesso")
            
        except Exception as e:
            logger.error(f"Erro ao criar pool de conexões: {e}")
            raise
    
    @contextmanager
    def get_connection(self):
        """
        Context manager para gerenciar conexões do pool
        Garante que a conexão seja retornada ao pool após o uso
        """
        connection = None
        try:
            connection = self.connection_pool.getconn()
            yield connection
        except Exception as e:
            if connection:
                connection.rollback()
            logger.error(f"Erro na conexão com o banco: {e}")
            raise
        finally:
            if connection:
                self.connection_pool.putconn(connection)
    
    @contextmanager
    def get_cursor(self):
        """
        Context manager para gerenciar cursor
        Facilita execução de queries com commit/rollback automático
        """
        with self.get_connection() as connection:
            cursor = connection.cursor()
            try:
                yield cursor
                connection.commit()
            except Exception as e:
                connection.rollback()
                logger.error(f"Erro na execução da query: {e}")
                raise
            finally:
                cursor.close()
    
    def test_connection(self):
        """Testa a conexão com o banco de dados"""
        try:
            with self.get_cursor() as cursor:
                cursor.execute("SELECT 1")
                result = cursor.fetchone()
                return result is not None
        except Exception as e:
            logger.error(f"Teste de conexão falhou: {e}")
            return False
    
    def close_all_connections(self):
        """Fecha todas as conexões do pool"""
        if self.connection_pool:
            self.connection_pool.closeall()
            logger.info("Todas as conexões foram fechadas")

# Instância global da conexão
db_connection = DatabaseConnection()
