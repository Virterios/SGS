import React, { useState } from 'react'
import './ProfessionalPage.css'

const ProfessionalPage = ({ onBack, onGoToLogin }) => {
  const [currentStep, setCurrentStep] = useState(1)
  const [personalData, setPersonalData] = useState({
    nome: '',
    sobrenome: '',
    email: '',
    telefone: '',
    senha: '',
    confirmarSenha: ''
  })
  const [addressData, setAddressData] = useState({
    cep: '',
    logradouro: '',
    numero: '',
    complemento: '',
    bairro: '',
    cidade: '',
    estado: ''
  })
  const [isLoadingCep, setIsLoadingCep] = useState(false)
  const [isSubmitting, setIsSubmitting] = useState(false)
  const [submitSuccess, setSubmitSuccess] = useState(false)

  const handlePersonalDataChange = (e) => {
    const { name, value } = e.target
    setPersonalData(prev => ({
      ...prev,
      [name]: value
    }))
  }

  const handleAddressChange = (e) => {
    const { name, value } = e.target
    setAddressData(prev => ({
      ...prev,
      [name]: value
    }))
  }

  const fetchAddressByCep = async (cep) => {
    const cleanCep = cep.replace(/\D/g, '')
    if (cleanCep.length !== 8) return

    setIsLoadingCep(true)
    try {
      const response = await fetch(`https://viacep.com.br/ws/${cleanCep}/json/`)
      const data = await response.json()
      
      if (!data.erro) {
        setAddressData(prev => ({
          ...prev,
          logradouro: data.logradouro || '',
          bairro: data.bairro || '',
          cidade: data.localidade || '',
          estado: data.uf || ''
        }))
      }
    } catch (error) {
      console.error('Erro ao buscar CEP:', error)
    } finally {
      setIsLoadingCep(false)
    }
  }

  const handleCepChange = (e) => {
    const { value } = e.target
    let formattedCep = value.replace(/\D/g, '')
    if (formattedCep.length > 5) {
      formattedCep = formattedCep.replace(/(\d{5})(\d)/, '$1-$2')
    }
    
    setAddressData(prev => ({
      ...prev,
      cep: formattedCep
    }))

    if (formattedCep.replace(/\D/g, '').length === 8) {
      fetchAddressByCep(formattedCep)
    }
  }

  const handleNextStep = (e) => {
    e.preventDefault()
    setCurrentStep(2)
  }

  const handleSubmit = async (e) => {
    e.preventDefault()
    setIsSubmitting(true)
    
    // Simular envio do formulário
    setTimeout(() => {
      setIsSubmitting(false)
      setSubmitSuccess(true)
      console.log('Dados do profissional:', { ...personalData, ...addressData })
    }, 1500)
  }

  if (submitSuccess) {
    return (
      <div className="professional-page">
        <header className="header">
          <div className="container">
            <h1 className="logo">SGS+</h1>
            <button className="back-button" onClick={onBack}>← Voltar</button>
          </div>
        </header>
        <main className="main-content">
          <div className="container">
            <div className="success-message">
              <h2>✅ Cadastro realizado com sucesso!</h2>
              <p>Bem-vindo(a), {personalData.nome}! Seu perfil profissional foi criado.</p>
              <div className="success-actions">
                <button className="primary-button" onClick={onGoToLogin}>
                  Fazer Login
                </button>
                <button className="secondary-button" onClick={() => {
                  setSubmitSuccess(false)
                  setCurrentStep(1)
                  setPersonalData({ nome: '', sobrenome: '', email: '', telefone: '', senha: '', confirmarSenha: '' })
                  setAddressData({ cep: '', logradouro: '', numero: '', complemento: '', bairro: '', cidade: '', estado: '' })
                }}>
                  Fazer novo cadastro
                </button>
              </div>
            </div>
          </div>
        </main>
      </div>
    )
  }

  return (
    <div className="professional-page">
      <header className="header">
        <div className="container">
          <h1 className="logo">SGS+</h1>
          <button className="back-button" onClick={onBack}>← Voltar</button>
        </div>
      </header>

      <main className="main-content">
        <div className="container">
          <div className="content">
            <h2 className="page-title">Cadastro de Profissional</h2>
            <p className="page-subtitle">
              Registre-se para oferecer seus serviços na plataforma
            </p>

            {/* Progress Indicator */}
            <div className="progress-indicator">
              <div className={`step ${currentStep >= 1 ? 'active' : ''}`}>
                <span className="step-number">1</span>
                <span className="step-label">Dados Pessoais</span>
              </div>
              <div className="progress-line"></div>
              <div className={`step ${currentStep >= 2 ? 'active' : ''}`}>
                <span className="step-number">2</span>
                <span className="step-label">Endereço</span>
              </div>
            </div>

            {/* Step 1: Personal Data */}
            {currentStep === 1 && (
              <form className="professional-form" onSubmit={handleNextStep}>
                <h3 className="section-title">Dados Pessoais</h3>
                
                <div className="form-row">
                  <div className="form-group">
                    <label htmlFor="nome">Nome *</label>
                    <input
                      type="text"
                      id="nome"
                      name="nome"
                      value={personalData.nome}
                      onChange={handlePersonalDataChange}
                      required
                      placeholder="Digite seu nome"
                    />
                  </div>
                  <div className="form-group">
                    <label htmlFor="sobrenome">Sobrenome *</label>
                    <input
                      type="text"
                      id="sobrenome"
                      name="sobrenome"
                      value={personalData.sobrenome}
                      onChange={handlePersonalDataChange}
                      required
                      placeholder="Digite seu sobrenome"
                    />
                  </div>
                </div>

                <div className="form-group">
                  <label htmlFor="email">E-mail *</label>
                  <input
                    type="email"
                    id="email"
                    name="email"
                    value={personalData.email}
                    onChange={handlePersonalDataChange}
                    required
                    placeholder="Digite seu e-mail"
                  />
                </div>

                <div className="form-group">
                  <label htmlFor="telefone">Telefone *</label>
                  <input
                    type="tel"
                    id="telefone"
                    name="telefone"
                    value={personalData.telefone}
                    onChange={handlePersonalDataChange}
                    required
                    placeholder="(11) 99999-9999"
                  />
                </div>

                <div className="form-row">
                  <div className="form-group">
                    <label htmlFor="senha">Senha *</label>
                    <input
                      type="password"
                      id="senha"
                      name="senha"
                      value={personalData.senha}
                      onChange={handlePersonalDataChange}
                      required
                      placeholder="Mínimo 6 caracteres"
                      minLength="6"
                    />
                  </div>
                  <div className="form-group">
                    <label htmlFor="confirmarSenha">Confirmar Senha *</label>
                    <input
                      type="password"
                      id="confirmarSenha"
                      name="confirmarSenha"
                      value={personalData.confirmarSenha}
                      onChange={handlePersonalDataChange}
                      required
                      placeholder="Digite a senha novamente"
                      minLength="6"
                    />
                  </div>
                </div>

                {personalData.senha && personalData.confirmarSenha && personalData.senha !== personalData.confirmarSenha && (
                  <div className="error-message">
                    As senhas não coincidem
                  </div>
                )}

                <button 
                  type="submit" 
                  className="next-button"
                  disabled={personalData.senha !== personalData.confirmarSenha || personalData.senha.length < 6}
                >
                  Próximo: Endereço →
                </button>
              </form>
            )}

            {/* Step 2: Address */}
            {currentStep === 2 && (
              <form className="professional-form" onSubmit={handleSubmit}>
                <h3 className="section-title">Endereço do Local de Atendimento</h3>
                
                <div className="form-group">
                  <label htmlFor="cep">CEP *</label>
                  <input
                    type="text"
                    id="cep"
                    name="cep"
                    value={addressData.cep}
                    onChange={handleCepChange}
                    required
                    placeholder="00000-000"
                    maxLength="9"
                  />
                  {isLoadingCep && <span className="loading-text">Buscando endereço...</span>}
                </div>

                <div className="form-group">
                  <label htmlFor="logradouro">Logradouro *</label>
                  <input
                    type="text"
                    id="logradouro"
                    name="logradouro"
                    value={addressData.logradouro}
                    onChange={handleAddressChange}
                    required
                    placeholder="Rua, Avenida, etc."
                  />
                </div>

                <div className="form-row">
                  <div className="form-group">
                    <label htmlFor="numero">Número *</label>
                    <input
                      type="text"
                      id="numero"
                      name="numero"
                      value={addressData.numero}
                      onChange={handleAddressChange}
                      required
                      placeholder="123"
                    />
                  </div>
                  <div className="form-group">
                    <label htmlFor="complemento">Complemento</label>
                    <input
                      type="text"
                      id="complemento"
                      name="complemento"
                      value={addressData.complemento}
                      onChange={handleAddressChange}
                      placeholder="Apto, Sala, etc."
                    />
                  </div>
                </div>

                <div className="form-group">
                  <label htmlFor="bairro">Bairro *</label>
                  <input
                    type="text"
                    id="bairro"
                    name="bairro"
                    value={addressData.bairro}
                    onChange={handleAddressChange}
                    required
                    placeholder="Nome do bairro"
                  />
                </div>

                <div className="form-row">
                  <div className="form-group">
                    <label htmlFor="cidade">Cidade *</label>
                    <input
                      type="text"
                      id="cidade"
                      name="cidade"
                      value={addressData.cidade}
                      onChange={handleAddressChange}
                      required
                      placeholder="Nome da cidade"
                    />
                  </div>
                  <div className="form-group">
                    <label htmlFor="estado">Estado *</label>
                    <input
                      type="text"
                      id="estado"
                      name="estado"
                      value={addressData.estado}
                      onChange={handleAddressChange}
                      required
                      placeholder="SP"
                      maxLength="2"
                    />
                  </div>
                </div>

                <div className="form-actions">
                  <button 
                    type="button" 
                    className="back-step-button"
                    onClick={() => setCurrentStep(1)}
                  >
                    ← Voltar
                  </button>
                  <button 
                    type="submit" 
                    className="submit-button"
                    disabled={isSubmitting}
                  >
                    {isSubmitting ? 'Cadastrando...' : 'Finalizar Cadastro'}
                  </button>
                </div>
              </form>
            )}
          </div>
        </div>
      </main>
    </div>
  )
}

export default ProfessionalPage