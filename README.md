# Sistema de Gestão de Salão (SGS)

Um sistema completo para gestão de salões de beleza e barbearias, desenvolvido em React com Vite.

## 📋 Sobre o Projeto

O SGS é uma aplicação web moderna que permite aos profissionais de beleza gerenciar seus negócios de forma eficiente, oferecendo funcionalidades para cadastro, agendamentos, gestão de serviços e dashboard administrativo.

## ✨ Funcionalidades

### Para Profissionais
- **Cadastro Completo**: Formulário com dados pessoais e endereço (integração com ViaCEP)
- **Sistema de Login**: Autenticação segura com validação de senha
- **Dashboard Administrativo**: Painel completo com:
  - Visualização de agendamentos do dia
  - Estatísticas de faturamento mensal
  - Métricas de desempenho (taxa de ocupação, avaliação média)
  - Gestão de serviços (adicionar, editar, remover)
  - **Gerador de Link de Agendamento**: Campo fixo para compartilhar com clientes

### Para Clientes
- **Sistema de Agendamento Online**: Interface intuitiva para:
  - Seleção de data via calendário interativo
  - Escolha de horários disponíveis
  - Seleção de serviços oferecidos
  - Preenchimento de dados pessoais
  - Confirmação via WhatsApp (simulação)

## 🛠️ Tecnologias Utilizadas

- **React 18**: Biblioteca principal para construção da interface
- **Vite**: Build tool moderna e rápida
- **CSS3**: Estilização com design responsivo
- **JavaScript ES6+**: Funcionalidades modernas do JavaScript
- **ViaCEP API**: Integração para busca automática de endereços

## 🎨 Design

- **Paleta de Cores**: 
  - Primária: `#1B2533` (azul escuro)
  - Secundária: `#E5E7EB` (cinza claro)
  - Acentos: `#374151`, `#4B5563`
- **Interface Responsiva**: Adaptável para desktop, tablet e mobile
- **UX Moderna**: Design limpo e intuitivo

## 🚀 Como Executar o Projeto

### Pré-requisitos
- Node.js (versão 16 ou superior)
- npm ou yarn

### Instalação

1. Clone o repositório:
```bash
git clone <url-do-repositorio>
cd SGS
```

2. Instale as dependências:
```bash
npm install
```

3. Execute o projeto em modo de desenvolvimento:
```bash
npm run dev
```

4. Acesse no navegador:
```
http://localhost:3001
```

### Build para Produção

```bash
npm run build
```

## 📱 Como Usar

### Para Profissionais

1. **Primeiro Acesso**:
   - Clique em "Cadastrar-se como Profissional"
   - Preencha todos os dados solicitados
   - Defina uma senha segura (mínimo 6 caracteres)

2. **Login**:
   - Use o botão "Já tenho cadastro" na tela inicial
   - Insira suas credenciais

3. **Dashboard**:
   - Visualize agendamentos do dia
   - Gerencie seus serviços
   - Copie o link de agendamento para compartilhar

### Para Clientes

1. **Agendamento**:
   - Acesse via link fornecido pelo profissional
   - Selecione data e horário desejados
   - Escolha o serviço
   - Preencha seus dados
   - Confirme via WhatsApp

## 🔗 Navegação

- **Página Inicial**: `/` - Tela de boas-vindas
- **Cadastro Profissional**: Fluxo completo de registro
- **Login Profissional**: Autenticação de usuários
- **Dashboard**: Painel administrativo
- **Agendamento**: `/#/booking` - Sistema de agendamento para clientes

## 📂 Estrutura do Projeto

```
SGS/
├── src/
│   ├── components/
│   │   ├── WelcomeScreen.jsx          # Tela inicial
│   │   ├── ProfessionalPage.jsx       # Cadastro de profissionais
│   │   ├── ProfessionalLogin.jsx      # Login de profissionais
│   │   ├── ProfessionalDashboard.jsx  # Dashboard administrativo
│   │   ├── BookingPage.jsx            # Sistema de agendamento
│   │   └── *.css                      # Arquivos de estilo
│   ├── App.jsx                        # Componente principal
│   ├── App.css                        # Estilos globais
│   └── main.jsx                       # Ponto de entrada
├── index.html
├── package.json
└── vite.config.js
```

## 🔧 Funcionalidades Técnicas

- **Roteamento por Hash**: Navegação via `window.location.hash`
- **Estado Local**: Gerenciamento com React Hooks
- **Validação de Formulários**: Validação em tempo real
- **Integração de APIs**: ViaCEP para busca de endereços
- **Responsividade**: Design adaptável para todos os dispositivos
- **Feedback Visual**: Estados de loading e confirmações

## 🎯 Próximas Funcionalidades

- [ ] Integração com banco de dados
- [ ] Sistema de notificações
- [ ] Relatórios avançados
- [ ] Integração real com WhatsApp
- [ ] Sistema de avaliações
- [ ] Gestão de estoque

## 📄 Licença

Este projeto está sob a licença MIT. Veja o arquivo [LICENSE](LICENSE) para mais detalhes.

## 🤝 Contribuição

Contribuições são bem-vindas! Sinta-se à vontade para:

1. Fazer fork do projeto
2. Criar uma branch para sua feature
3. Commit suas mudanças
4. Push para a branch
5. Abrir um Pull Request

---

**Desenvolvido com ❤️ para profissionais de beleza**