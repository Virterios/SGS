#!/usr/bin/env python
"""
Arquivo principal para executar a aplicação Flask com arquitetura DAO
"""

from app.app import create_app
import os

if __name__ == '__main__':
    # Cria a aplicação
    app = create_app()
    
    # Configurações de execução
    debug_mode = os.environ.get('FLASK_DEBUG', 'False').lower() == 'true'
    host = os.environ.get('FLASK_HOST', '127.0.0.1')
    port = int(os.environ.get('FLASK_PORT', 5000))
    
    print("🚀 Iniciando aplicação Flask com arquitetura DAO")
    print(f"📡 Servidor: http://{host}:{port}")
    print("📋 Rotas disponíveis:")
    print("   GET    /api/users                    - Lista usuários")
    print("   GET    /api/users/{id}               - Busca usuário por ID")
    print("   POST   /api/users                    - Cria usuário")
    print("   PUT    /api/users/{id}               - Atualiza usuário")
    print("   DELETE /api/users/{id}               - Remove usuário")
    print("   GET    /api/users/search?name=X      - Busca por nome")
    print("   GET    /api/users/by-email/{email}   - Busca por email")
    print("   GET    /api/users/without-phone      - Usuários sem telefone")
    print("   GET    /api/users/count              - Contagem de usuários")
    print("   POST   /api/users/bulk               - Criação em lote")
    print("=" * 60)
    
    # Executa a aplicação
    app.run(
        host=host,
        port=port,
        debug=debug_mode
    )
