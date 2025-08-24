from typing import List, Dict, Any, Optional
import logging
from .base_dao import BaseDAO
from .database_connection import db_connection

logger = logging.getLogger(__name__)

class CompanyDAO(BaseDAO):
    """
    Data Access Object para a tabela company
    Implementa operações específicas para empresas além das operações CRUD básicas
    """
    
    def __init__(self):
        super().__init__(db_connection)
    
    def get_table_name(self) -> str:
        """Retorna o nome da tabela"""
        return "company"
    
    def get_primary_key(self) -> str:
        """Retorna o nome da chave primária"""
        return "company_code"
    
    def find_by_name(self, name: str) -> Optional[Dict[str, Any]]:
        """
        Busca uma empresa pelo nome
        
        Args:
            name: Nome da empresa
            
        Returns:
            Dicionário com os dados da empresa ou None se não encontrado
        """
        try:
            query = "SELECT * FROM company WHERE name = %s"
            
            with self.db_connection.get_cursor() as cursor:
                cursor.execute(query, (name,))
                result = cursor.fetchone()
                
                if result:
                    logger.info(f"Empresa encontrada pelo nome: {name}")
                    return dict(result)
                    
        except Exception as e:
            logger.error(f"Erro ao buscar empresa por nome {name}: {e}")
            raise
        
        return None
    
    def search_by_name_pattern(self, pattern: str) -> List[Dict[str, Any]]:
        """
        Busca empresas por padrão no nome
        
        Args:
            pattern: Padrão para busca no nome
            
        Returns:
            Lista de empresas que correspondem ao padrão
        """
        try:
            query = "SELECT * FROM company WHERE name ILIKE %s ORDER BY name"
            pattern = f"%{pattern}%"
            
            with self.db_connection.get_cursor() as cursor:
                cursor.execute(query, (pattern,))
                results = cursor.fetchall()
                
                companies = [dict(row) for row in results]
                logger.info(f"Encontradas {len(companies)} empresas com padrão: {pattern}")
                return companies
                
        except Exception as e:
            logger.error(f"Erro ao buscar empresas por padrão {pattern}: {e}")
            raise
    
    def get_company_with_users(self, company_id: int) -> Optional[Dict[str, Any]]:
        """
        Busca uma empresa com seus usuários
        
        Args:
            company_id: ID da empresa
            
        Returns:
            Dicionário com dados da empresa e usuários
        """
        try:
            query = """
                SELECT 
                    c.company_code,
                    c.name as company_name,
                    u.user_code,
                    u.fullname,
                    u.email,
                    p.number as phone_number
                FROM company c
                LEFT JOIN company_service cs ON c.company_code = cs.company_code
                LEFT JOIN users u ON cs.user_code = u.user_code
                LEFT JOIN phone p ON u.phone_code = p.phone_code
                WHERE c.company_code = %s
                ORDER BY u.fullname
            """
            
            with self.db_connection.get_cursor() as cursor:
                cursor.execute(query, (company_id,))
                results = cursor.fetchall()
                
                if not results:
                    return None
                
                # Organiza os dados
                company_data = {
                    'company_code': results[0]['company_code'],
                    'company_name': results[0]['company_name'],
                    'users': []
                }
                
                for row in results:
                    if row['user_code']:  # Se há usuário
                        user_data = {
                            'user_code': row['user_code'],
                            'fullname': row['fullname'],
                            'email': row['email'],
                            'phone_number': row['phone_number']
                        }
                        company_data['users'].append(user_data)
                
                logger.info(f"Empresa {company_id} encontrada com {len(company_data['users'])} usuários")
                return company_data
                
        except Exception as e:
            logger.error(f"Erro ao buscar empresa {company_id} com usuários: {e}")
            raise
    
    def get_company_with_branches(self, company_id: int) -> Optional[Dict[str, Any]]:
        """
        Busca uma empresa com suas filiais
        
        Args:
            company_id: ID da empresa
            
        Returns:
            Dicionário com dados da empresa e filiais
        """
        try:
            query = """
                SELECT 
                    c.company_code,
                    c.name as company_name,
                    b.branch_code,
                    b.branch
                FROM company c
                LEFT JOIN company_branch cb ON c.company_code = cb.company_code
                LEFT JOIN branch b ON cb.branch_code = b.branch_code
                WHERE c.company_code = %s
                ORDER BY b.branch
            """
            
            with self.db_connection.get_cursor() as cursor:
                cursor.execute(query, (company_id,))
                results = cursor.fetchall()
                
                if not results:
                    return None
                
                # Organiza os dados
                company_data = {
                    'company_code': results[0]['company_code'],
                    'company_name': results[0]['company_name'],
                    'branches': []
                }
                
                for row in results:
                    if row['branch_code']:  # Se há filial
                        branch_data = {
                            'branch_code': row['branch_code'],
                            'branch': row['branch']
                        }
                        company_data['branches'].append(branch_data)
                
                logger.info(f"Empresa {company_id} encontrada com {len(company_data['branches'])} filiais")
                return company_data
                
        except Exception as e:
            logger.error(f"Erro ao buscar empresa {company_id} com filiais: {e}")
            raise
    
    def get_company_with_addresses(self, company_id: int) -> Optional[Dict[str, Any]]:
        """
        Busca uma empresa com seus endereços completos
        
        Args:
            company_id: ID da empresa
            
        Returns:
            Dicionário com dados da empresa e endereços
        """
        try:
            query = """
                SELECT 
                    c.company_code,
                    c.name as company_name,
                    a.address_code,
                    a.cep,
                    a.number,
                    an.street,
                    an.neighboorhod,
                    s.state,
                    co.country
                FROM company c
                LEFT JOIN company_address ca ON c.company_code = ca.company_code
                LEFT JOIN address a ON ca.address_code = a.address_code
                LEFT JOIN address_neighborhod an ON a.neighboorhood_code = an.neighboorhod_code
                LEFT JOIN address_state s ON an.state_code = s.state_code
                LEFT JOIN country co ON s.country_code = co.country_code
                WHERE c.company_code = %s
                ORDER BY a.address_code
            """
            
            with self.db_connection.get_cursor() as cursor:
                cursor.execute(query, (company_id,))
                results = cursor.fetchall()
                
                if not results:
                    return None
                
                # Organiza os dados
                company_data = {
                    'company_code': results[0]['company_code'],
                    'company_name': results[0]['company_name'],
                    'addresses': []
                }
                
                for row in results:
                    if row['address_code']:  # Se há endereço
                        address_data = {
                            'address_code': row['address_code'],
                            'cep': row['cep'],
                            'number': row['number'],
                            'street': row['street'],
                            'neighboorhod': row['neighboorhod'],
                            'state': row['state'],
                            'country': row['country']
                        }
                        company_data['addresses'].append(address_data)
                
                logger.info(f"Empresa {company_id} encontrada com {len(company_data['addresses'])} endereços")
                return company_data
                
        except Exception as e:
            logger.error(f"Erro ao buscar empresa {company_id} com endereços: {e}")
            raise
    
    def name_exists(self, name: str, exclude_company_id: Optional[int] = None) -> bool:
        """
        Verifica se um nome de empresa já está em uso
        
        Args:
            name: Nome a ser verificado
            exclude_company_id: ID da empresa a ser excluída da verificação
            
        Returns:
            True se o nome já existe, False caso contrário
        """
        try:
            if exclude_company_id:
                query = "SELECT 1 FROM company WHERE name = %s AND company_code != %s LIMIT 1"
                params = (name, exclude_company_id)
            else:
                query = "SELECT 1 FROM company WHERE name = %s LIMIT 1"
                params = (name,)
            
            with self.db_connection.get_cursor() as cursor:
                cursor.execute(query, params)
                result = cursor.fetchone()
                
                return result is not None
                
        except Exception as e:
            logger.error(f"Erro ao verificar existência do nome {name}: {e}")
            raise
    
    def add_user_to_company(self, company_id: int, user_id: int) -> bool:
        """
        Adiciona um usuário a uma empresa (tabela company_service)
        
        Args:
            company_id: ID da empresa
            user_id: ID do usuário
            
        Returns:
            True se foi adicionado com sucesso, False caso contrário
        """
        try:
            # Verifica se a relação já existe
            check_query = "SELECT 1 FROM company_service WHERE company_code = %s AND user_code = %s"
            
            with self.db_connection.get_cursor() as cursor:
                cursor.execute(check_query, (company_id, user_id))
                if cursor.fetchone():
                    logger.info(f"Usuário {user_id} já está associado à empresa {company_id}")
                    return True
                
                # Adiciona a relação
                insert_query = "INSERT INTO company_service (company_code, user_code) VALUES (%s, %s)"
                cursor.execute(insert_query, (company_id, user_id))
                
                logger.info(f"Usuário {user_id} adicionado à empresa {company_id}")
                return True
                
        except Exception as e:
            logger.error(f"Erro ao adicionar usuário {user_id} à empresa {company_id}: {e}")
            raise
    
    def remove_user_from_company(self, company_id: int, user_id: int) -> bool:
        """
        Remove um usuário de uma empresa (tabela company_service)
        
        Args:
            company_id: ID da empresa
            user_id: ID do usuário
            
        Returns:
            True se foi removido com sucesso, False caso contrário
        """
        try:
            query = "DELETE FROM company_service WHERE company_code = %s AND user_code = %s"
            
            with self.db_connection.get_cursor() as cursor:
                cursor.execute(query, (company_id, user_id))
                removed = cursor.rowcount > 0
                
                if removed:
                    logger.info(f"Usuário {user_id} removido da empresa {company_id}")
                
                return removed
                
        except Exception as e:
            logger.error(f"Erro ao remover usuário {user_id} da empresa {company_id}: {e}")
            raise

# Instância global do CompanyDAO
company_dao = CompanyDAO()
