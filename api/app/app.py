from flask import Flask
from flask_cors import CORS
import logging
import atexit

# Imports da arquitetura DAO
from app.dao.database_connection import db_connection
from app.config import Config

# Configuração de logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

def create_app():
    """Cria e configura a aplicação Flask com arquitetura DAO"""
    app = Flask(__name__)
    
    # Configurações básicas
    CORS(app)
    app.config.from_object(Config)
    
    # Inicializa conexão DAO
    initialize_dao_connection(app)
    
    # Registra shutdown handler
    register_shutdown_handler()
    
    # Registra blueprints/routes
    register_blueprints(app)
    
    logger.info("Aplicação Flask inicializada com arquitetura DAO")
    return app

def initialize_dao_connection(app):
    """Inicializa e testa a conexão DAO"""
    try:
        with app.app_context():
            # Testa a conexão com o banco
            if db_connection.test_connection():
                logger.info("✅ Conexão DAO inicializada com sucesso")
                
                # Adiciona informações da conexão ao contexto da app
                app.dao_connection = db_connection
                
            else:
                logger.error("❌ Falha na inicialização da conexão DAO")
                raise RuntimeError("Não foi possível conectar ao banco de dados")
                
    except Exception as e:
        logger.error(f"Erro ao inicializar conexão DAO: {e}")
        raise

def register_shutdown_handler():
    """Registra handler para fechar conexões ao encerrar aplicação"""
    def shutdown_dao_connection():
        try:
            db_connection.close_all_connections()
            logger.info("Conexões DAO fechadas com sucesso")
        except Exception as e:
            logger.error(f"Erro ao fechar conexões DAO: {e}")
    
    # Registra o handler para ser executado ao encerrar a aplicação
    atexit.register(shutdown_dao_connection)

def register_blueprints(app):
    """Registra blueprints da aplicação"""
    from app.routes import user_routes
    app.register_blueprint(user_routes.bp)
    
    logger.info("Blueprints registrados com sucesso")
    