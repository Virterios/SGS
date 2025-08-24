# Arquitetura DAO - Data Access Object

Esta documentação descreve a nova arquitetura DAO implementada para substituir o SQLAlchemy ORM por conexões puras com PostgreSQL.

## 📁 Estrutura do Projeto

```
app/
├── dao/                    # Data Access Objects
│   ├── __init__.py
│   ├── database_connection.py  # Gerenciamento de conexões
│   ├── base_dao.py            # Classe base com CRUD genérico
│   └── user_dao.py            # DAO específico para users
├── entities/               # Entidades de domínio
│   ├── __init__.py
│   └── user_entity.py         # Entidade User
├── services/               # Camada de serviços
│   ├── __init__.py
│   └── user_service.py        # Serviços de usuário
└── models/                # Models antigos (podem ser removidos)
```

## 🔧 Componentes da Arquitetura

### 1. DatabaseConnection (`database_connection.py`)
- **Responsabilidade**: Gerenciar conexões com PostgreSQL
- **Características**:
  - Pool de conexões para performance
  - Context managers para segurança
  - Tratamento automático de transações
  - Logging de operações

### 2. BaseDAO (`base_dao.py`)
- **Responsabilidade**: Operações CRUD genéricas
- **Métodos disponíveis**:
  - `create(data)` - Criar registro
  - `find_by_id(id)` - Buscar por ID
  - `find_all(limit, offset)` - Listar todos
  - `update(id, data)` - Atualizar registro
  - `delete(id)` - Remover registro
  - `exists(id)` - Verificar existência
  - `count()` - Contar registros

### 3. UserDAO (`user_dao.py`)
- **Responsabilidade**: Operações específicas para usuários
- **Métodos adicionais**:
  - `find_by_email(email)`
  - `find_by_phone_code(phone_code)`
  - `search_by_name(pattern)`
  - `get_users_with_phone_details()` - JOIN com tabela phone
  - `get_user_with_phone_details(user_id)`
  - `email_exists(email, exclude_id)`
  - `get_users_without_phone()`
  - `update_phone(user_id, phone_code)`
  - `bulk_create(users_data)`

### 4. User Entity (`user_entity.py`)
- **Responsabilidade**: Representar dados de usuário
- **Características**:
  - Dataclass para simplicidade
  - Métodos de conversão (from_dict, to_dict)
  - Validações básicas
  - Métodos para preparar dados (create/update)

### 5. UserService (`user_service.py`)
- **Responsabilidade**: Lógica de negócio
- **Funcionalidades**:
  - Validações complexas
  - Orquestração de operações
  - Tratamento de erros
  - Interface simplificada para controllers

## 📋 Estrutura do Banco de Dados

### Tabelas Implementadas:

```sql
-- Tabela de usuários
CREATE TABLE "users" (
  "user_code" serial PRIMARY KEY,
  "fullname" varchar(255),
  "email" varchar(255),
  "phone_code" int
);

-- Tabela de telefones
CREATE TABLE "phone" (
  "phone_code" serial PRIMARY KEY,
  "number" varchar(150)
);

-- Tabela de empresas
CREATE TABLE "company" (
  "company_code" serial PRIMARY KEY,
  "name" varchar(155)
);

-- Tabela de relacionamento usuário-empresa
CREATE TABLE "company_service" (
  "user_code" int,
  "company_code" int
);

-- Tabela de filiais
CREATE TABLE "branch" (
  "branch_code" serial PRIMARY KEY,
  "branch" varchar(100)
);

-- Tabela de relacionamento empresa-filial
CREATE TABLE "company_branch" (
  "company_branch_code" serial PRIMARY KEY,
  "company_code" int,
  "branch_code" int
);

-- Tabelas de endereçamento
CREATE TABLE "country" (
  "country_code" serial PRIMARY KEY,
  "country" varchar(100)
);

CREATE TABLE "address_state" (
  "state_code" serial PRIMARY KEY,
  "state" varchar(100),
  "country_code" int
);

CREATE TABLE "address_neighborhod" (
  "neighboorhod_code" serial PRIMARY KEY,
  "street" varchar(150),
  "neighboorhod" varchar(100),
  "state_code" int
);

CREATE TABLE "address" (
  "address_code" serial PRIMARY KEY,
  "cep" varchar(50),
  "number" varchar(20),
  "neighboorhood_code" int
);

CREATE TABLE "company_address" (
  "id" serial PRIMARY KEY,
  "company_code" int,
  "address_code" int
);
```

## 🚀 Como Usar

### Instalação de Dependências

```bash
pip install -r requirements.txt
```

### Configuração do Banco

Configure a variável de ambiente no `.env`:
```
DATABASE_URL=postgresql://usuario:senha@host:porta/database
```

### Exemplo Básico de Uso

```python
from app.services.user_service import user_service

# Criar usuário
user_data = {
    "fullname": "João Silva",
    "email": "joao@email.com",
    "phone_code": None
}
new_user = user_service.create_user(user_data)

# Buscar usuário
user = user_service.get_user_by_id(new_user.user_code)

# Atualizar usuário
update_data = {"fullname": "João Santos"}
updated_user = user_service.update_user(user.user_code, update_data)

# Listar usuários
users = user_service.get_all_users(limit=10)

# Buscar por email
user = user_service.get_user_by_email("joao@email.com")

# Remover usuário
success = user_service.delete_user(user.user_code)
```

### Operações Avançadas

```python
# Buscar com detalhes do telefone (JOIN)
users = user_service.get_all_users(include_phone_details=True)

# Buscar por padrão no nome
users = user_service.search_users_by_name("João")

# Criar usuários em lote
users_data = [
    {"fullname": "User 1", "email": "user1@email.com"},
    {"fullname": "User 2", "email": "user2@email.com"}
]
created_users = user_service.create_users_bulk(users_data)

# Usuários sem telefone
users = user_service.get_users_without_phone()

# Contar usuários
total = user_service.get_user_count()
```

## 🧪 Teste da Implementação

Execute o arquivo de exemplo:
```bash
python example_usage.py
```

## ✅ Vantagens da Arquitetura DAO

1. **Performance**: Conexões puras são mais rápidas que ORM
2. **Controle**: Controle total sobre as queries SQL
3. **Flexibilidade**: Fácil implementação de queries complexas
4. **Separação**: Clara separação entre camadas
5. **Manutenibilidade**: Código organizado e reutilizável
6. **Testabilidade**: Fácil de testar e mockar

## 🔄 Migração do SQLAlchemy

Para migrar do modelo atual:

1. **Mantenha** os models existentes temporariamente
2. **Implemente** gradualmente os DAOs
3. **Atualize** controllers para usar services
4. **Teste** extensivamente
5. **Remove** models antigos quando seguro

### Exemplo de Migração de Controller

**Antes (com SQLAlchemy)**:
```python
from app.models.user_model import Users

def get_user(user_id):
    return Users.query.get(user_id)
```

**Depois (com DAO)**:
```python
from app.services.user_service import user_service

def get_user(user_id):
    return user_service.get_user_by_id(user_id)
```

## 📝 Notas Importantes

1. **Pool de Conexões**: Configurado para 1-10 conexões
2. **Transações**: Automáticas com context managers
3. **Logging**: Configurado para debugging
4. **Validações**: Implementadas tanto na entidade quanto no serviço
5. **Tratamento de Erros**: Exceções são propagadas com logging

## 🔧 Próximos Passos

1. Implementar DAOs para outras tabelas (phone, etc.)
2. Adicionar testes unitários
3. Implementar cache se necessário
4. Adicionar métricas de performance
5. Documentar APIs REST que usam os services

## 📞 Suporte

Para dúvidas sobre esta arquitetura, consulte os exemplos em `example_usage.py` ou revise os comentários no código.
