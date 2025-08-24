"""
Exemplo de uso da arquitetura DAO completa
Este arquivo demonstra como usar a nova arquitetura com DAOs para todas as entidades
"""

import logging
from app.services.user_service import user_service
from app.services.phone_service import phone_service
from app.dao.database_connection import db_connection

# Configuração de logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def test_database_connection():
    """Testa a conexão com o banco de dados"""
    print("=== Testando Conexão com Banco ===")
    
    try:
        if db_connection.test_connection():
            print("✅ Conexão com banco de dados funcionando!")
        else:
            print("❌ Falha na conexão com banco de dados")
    except Exception as e:
        print(f"❌ Erro ao testar conexão: {e}")

def example_crud_operations():
    """Demonstra operações CRUD básicas"""
    print("\n=== Operações CRUD com Usuários ===")
    
    try:
        # 1. Criar um novo usuário
        print("\n1. Criando novo usuário...")
        user_data = {
            "fullname": "João Silva",
            "email": "joao.silva@email.com",
            "phone_code": None
        }
        
        created_user = user_service.create_user(user_data)
        if created_user:
            print(f"✅ Usuário criado: {created_user}")
            user_id = created_user.user_code
        else:
            print("❌ Falha ao criar usuário")
            return
        
        # 2. Buscar usuário por ID
        print(f"\n2. Buscando usuário por ID {user_id}...")
        found_user = user_service.get_user_by_id(user_id)
        if found_user:
            print(f"✅ Usuário encontrado: {found_user}")
        else:
            print(f"❌ Usuário {user_id} não encontrado")
        
        # 3. Buscar usuário por email
        print(f"\n3. Buscando usuário por email...")
        user_by_email = user_service.get_user_by_email("joao.silva@email.com")
        if user_by_email:
            print(f"✅ Usuário encontrado por email: {user_by_email}")
        else:
            print("❌ Usuário não encontrado por email")
        
        # 4. Atualizar usuário
        print(f"\n4. Atualizando usuário {user_id}...")
        update_data = {
            "fullname": "João Silva Santos",
            "phone_code": 1  # Assumindo que existe um telefone com code 1
        }
        
        updated_user = user_service.update_user(user_id, update_data)
        if updated_user:
            print(f"✅ Usuário atualizado: {updated_user}")
        else:
            print("❌ Falha ao atualizar usuário")
        
        # 5. Listar todos os usuários
        print(f"\n5. Listando todos os usuários...")
        all_users = user_service.get_all_users(limit=10)
        print(f"✅ Encontrados {len(all_users)} usuários:")
        for user in all_users:
            print(f"   - {user}")
        
        # 6. Buscar usuários por nome
        print(f"\n6. Buscando usuários por nome 'João'...")
        users_by_name = user_service.search_users_by_name("João")
        print(f"✅ Encontrados {len(users_by_name)} usuários com nome 'João':")
        for user in users_by_name:
            print(f"   - {user}")
        
        # 7. Contar total de usuários
        print(f"\n7. Contando total de usuários...")
        total_users = user_service.get_user_count()
        print(f"✅ Total de usuários no sistema: {total_users}")
        
        # 8. Buscar usuários sem telefone
        print(f"\n8. Buscando usuários sem telefone...")
        users_without_phone = user_service.get_users_without_phone()
        print(f"✅ Usuários sem telefone: {len(users_without_phone)}")
        
        # 9. Remover usuário (comentado para não remover dados de teste)
        print(f"\n9. Removendo usuário {user_id}...")
        # success = user_service.delete_user(user_id)
        # if success:
        #     print(f"✅ Usuário {user_id} removido com sucesso")
        # else:
        #     print(f"❌ Falha ao remover usuário {user_id}")
        print("(Operação comentada para manter dados de teste)")
        
    except Exception as e:
        logger.error(f"Erro nas operações CRUD: {e}")

def example_bulk_operations():
    """Demonstra operações em lote"""
    print("\n=== Operações em Lote ===")
    
    try:
        # Criar múltiplos usuários
        users_data = [
            {
                "fullname": "Maria Santos",
                "email": "maria.santos@email.com",
                "phone_code": None
            },
            {
                "fullname": "Pedro Oliveira",
                "email": "pedro.oliveira@email.com",
                "phone_code": None
            },
            {
                "fullname": "Ana Costa",
                "email": "ana.costa@email.com",
                "phone_code": None
            }
        ]
        
        print(f"Criando {len(users_data)} usuários em lote...")
        created_users = user_service.create_users_bulk(users_data)
        print(f"✅ Criados {len(created_users)} usuários:")
        for user in created_users:
            print(f"   - {user}")
            
    except Exception as e:
        logger.error(f"Erro nas operações em lote: {e}")

def example_advanced_queries():
    """Demonstra consultas avançadas com JOIN"""
    print("\n=== Consultas Avançadas ===")
    
    try:
        # Buscar usuários com detalhes do telefone
        print("1. Buscando usuários com detalhes do telefone...")
        users_with_phone = user_service.get_all_users(include_phone_details=True, limit=5)
        print(f"✅ Usuários com detalhes do telefone ({len(users_with_phone)}):")
        for user in users_with_phone:
            phone_info = f" | Tel: {user.phone_number} ({user.})" if user.phone_number else " | Sem telefone"
            print(f"   - {user.fullname} ({user.email}){phone_info}")
        
        # Buscar um usuário específico com detalhes do telefone
        if users_with_phone:
            user_id = users_with_phone[0].user_code
            print(f"\n2. Buscando usuário {user_id} com detalhes do telefone...")
            user_with_phone = user_service.get_user_by_id(user_id, include_phone_details=True)
            if user_with_phone:
                print(f"✅ Usuário encontrado: {user_with_phone}")
                print(f"   - Telefone: {user_with_phone.phone_number}")
                print(f"   - País: {user_with_phone.}")
                print(f"   - Tipo: {user_with_phone.phone_type}")
            
    except Exception as e:
        logger.error(f"Erro nas consultas avançadas: {e}")

if __name__ == "__main__":
    print("🚀 Demonstração da Arquitetura DAO")
    print("=" * 50)
    
    # Teste de conexão
    test_database_connection()
    
    # Operações CRUD
    example_crud_operations()
    
    # Operações em lote
    example_bulk_operations()
    
    # Consultas avançadas
    example_advanced_queries()
    
    print("\n" + "=" * 50)
    print("✅ Demonstração concluída!")
