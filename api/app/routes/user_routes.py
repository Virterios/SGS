from flask import Blueprint, request, jsonify
from app.services.user_service import user_service
import logging

logger = logging.getLogger(__name__)

# Blueprint para rotas de usuários
bp = Blueprint('users', __name__, url_prefix='/api/users')

@bp.route('', methods=['GET'])
def get_users():
    """
    GET /api/users
    Lista todos os usuários com paginação opcional
    """
    try:
        # Parâmetros de query
        limit = request.args.get('limit', type=int)
        offset = request.args.get('offset', type=int)
        include_phone = request.args.get('include_phone', 'true').lower() == 'true'
        
        users = user_service.get_all_users(limit=limit, offset=offset, include_phone_details=include_phone)
        
        return jsonify({
            'success': True,
            'data': [user.to_dict(include_phone_details=include_phone) for user in users],
            'count': len(users)
        }), 200
        
    except Exception as e:
        logger.error(f"Erro ao listar usuários: {e}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@bp.route('/<int:user_id>', methods=['GET'])
def get_user(user_id):
    """
    GET /api/users/{user_id}
    Busca um usuário específico por ID
    """
    try:
        include_phone = request.args.get('include_phone', 'false').lower() == 'true'
        
        user = user_service.get_user_by_id(user_id, include_phone_details=include_phone)
        
        if user:
            return jsonify({
                'success': True,
                'data': user.to_dict(include_phone_details=include_phone)
            }), 200
        else:
            return jsonify({
                'success': False,
                'error': 'Usuário não encontrado'
            }), 404
            
    except Exception as e:
        logger.error(f"Erro ao buscar usuário {user_id}: {e}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@bp.route('', methods=['POST'])
def create_user():
    """
    POST /api/users
    Cria um novo usuário
    """
    try:
        data = request.get_json()
        
        if not data:
            return jsonify({
                'success': False,
                'error': 'Dados não fornecidos'
            }), 400
        
        user = user_service.create_user(data)
        
        if user:
            return jsonify({
                'success': True,
                'data': user.to_dict(),
                'message': 'Usuário criado com sucesso'
            }), 201
        else:
            return jsonify({
                'success': False,
                'error': 'Falha ao criar usuário'
            }), 500
            
    except ValueError as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 400
    except Exception as e:
        logger.error(f"Erro ao criar usuário: {e}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@bp.route('/<int:user_id>', methods=['PUT'])
def update_user(user_id):
    """
    PUT /api/users/{user_id}
    Atualiza um usuário existente
    """
    try:
        data = request.get_json()
        
        if not data:
            return jsonify({
                'success': False,
                'error': 'Dados não fornecidos'
            }), 400
        
        user = user_service.update_user(user_id, data)
        
        if user:
            return jsonify({
                'success': True,
                'data': user.to_dict(),
                'message': 'Usuário atualizado com sucesso'
            }), 200
        else:
            return jsonify({
                'success': False,
                'error': 'Falha ao atualizar usuário'
            }), 500
            
    except ValueError as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 400
    except Exception as e:
        logger.error(f"Erro ao atualizar usuário {user_id}: {e}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@bp.route('/<int:user_id>', methods=['DELETE'])
def delete_user(user_id):
    """
    DELETE /api/users/{user_id}
    Remove um usuário
    """
    try:
        success = user_service.delete_user(user_id)
        
        if success:
            return jsonify({
                'success': True,
                'message': 'Usuário removido com sucesso'
            }), 200
        else:
            return jsonify({
                'success': False,
                'error': 'Falha ao remover usuário'
            }), 500
            
    except ValueError as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 404
    except Exception as e:
        logger.error(f"Erro ao remover usuário {user_id}: {e}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@bp.route('/search', methods=['GET'])
def search_users():
    """
    GET /api/users/search?name={pattern}
    Busca usuários por padrão no nome
    """
    try:
        name_pattern = request.args.get('name')
        
        if not name_pattern:
            return jsonify({
                'success': False,
                'error': 'Parâmetro name é obrigatório'
            }), 400
        
        users = user_service.search_users_by_name(name_pattern)
        
        return jsonify({
            'success': True,
            'data': [user.to_dict() for user in users],
            'count': len(users)
        }), 200
        
    except Exception as e:
        logger.error(f"Erro ao buscar usuários por nome: {e}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@bp.route('/by-email/<email>', methods=['GET'])
def get_user_by_email(email):
    """
    GET /api/users/by-email/{email}
    Busca usuário por email
    """
    try:
        user = user_service.get_user_by_email(email)
        
        if user:
            return jsonify({
                'success': True,
                'data': user.to_dict()
            }), 200
        else:
            return jsonify({
                'success': False,
                'error': 'Usuário não encontrado'
            }), 404
            
    except Exception as e:
        logger.error(f"Erro ao buscar usuário por email {email}: {e}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@bp.route('/without-phone', methods=['GET'])
def get_users_without_phone():
    """
    GET /api/users/without-phone
    Lista usuários sem telefone cadastrado
    """
    try:
        users = user_service.get_users_without_phone()
        
        return jsonify({
            'success': True,
            'data': [user.to_dict() for user in users],
            'count': len(users)
        }), 200
        
    except Exception as e:
        logger.error(f"Erro ao buscar usuários sem telefone: {e}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@bp.route('/count', methods=['GET'])
def get_user_count():
    """
    GET /api/users/count
    Retorna o total de usuários cadastrados
    """
    try:
        count = user_service.get_user_count()
        
        return jsonify({
            'success': True,
            'count': count
        }), 200
        
    except Exception as e:
        logger.error(f"Erro ao contar usuários: {e}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@bp.route('/bulk', methods=['POST'])
def create_users_bulk():
    """
    POST /api/users/bulk
    Cria múltiplos usuários em lote
    """
    try:
        data = request.get_json()
        
        if not data or not isinstance(data, list):
            return jsonify({
                'success': False,
                'error': 'Dados devem ser uma lista de usuários'
            }), 400
        
        users = user_service.create_users_bulk(data)
        
        return jsonify({
            'success': True,
            'data': [user.to_dict() for user in users],
            'count': len(users),
            'message': f'{len(users)} usuários criados com sucesso'
        }), 201
        
    except ValueError as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 400
    except Exception as e:
        logger.error(f"Erro ao criar usuários em lote: {e}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500
