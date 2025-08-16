import React, { useState } from 'react'
import './ClientPage.css'

const ClientPage = ({ onBack, onBookingClick }) => {
  const [formData, setFormData] = useState({
    nome: '',
    sobrenome: '',
    email: '',
    telefone: ''
  })
  const [isSubmitting, setIsSubmitting] = useState(false)
  const [submitSuccess, setSubmitSuccess] = useState(false)

  const handleInputChange = (e) => {
    const { name, value } = e.target
    setFormData(prev => ({
      ...prev,
      [name]: value
    }))
  }

  const handleSubmit = async (e) => {
    e.preventDefault()
    setIsSubmitting(true)
    
    // Simular envio do formulário
    setTimeout(() => {
      setIsSubmitting(false)
      setSubmitSuccess(true)
      console.log('Dados do cliente:', formData)
    }, 1500)
  }

  if (submitSuccess) {
    return (
      <div className="client-page">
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
              <p>Bem-vindo(a), {formData.nome}! Agora você pode agendar seus atendimentos.</p>
              <div className="success-buttons">
                <button className="primary-button" onClick={onBookingClick}>
                  Agendar Horário
                </button>
                <button className="secondary-button" onClick={() => setSubmitSuccess(false)}>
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
    <div className="client-page">
      <header className="header">
        <div className="container">
          <h1 className="logo">SGS+</h1>
          <button className="back-button" onClick={onBack}>← Voltar</button>
        </div>
      </header>

      <main className="main-content">
        <div className="container">
          <div className="content">
            <div className="page-header">
              <h2 className="page-title">Cadastro de Cliente</h2>
              <p className="page-subtitle">
                Preencha seus dados para começar a agendar atendimentos
              </p>
              <div className="quick-actions">
                <p>Já tem cadastro?</p>
                <button className="link-button" onClick={onBookingClick}>
                  Ir direto para agendamento →
                </button>
              </div>
            </div>

            <form className="client-form" onSubmit={handleSubmit}>
              <div className="form-row">
                <div className="form-group">
                  <label htmlFor="nome">Nome *</label>
                  <input
                    type="text"
                    id="nome"
                    name="nome"
                    value={formData.nome}
                    onChange={handleInputChange}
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
                    value={formData.sobrenome}
                    onChange={handleInputChange}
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
                  value={formData.email}
                  onChange={handleInputChange}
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
                  value={formData.telefone}
                  onChange={handleInputChange}
                  required
                  placeholder="(11) 99999-9999"
                />
              </div>

              <button 
                type="submit" 
                className="submit-button"
                disabled={isSubmitting}
              >
                {isSubmitting ? 'Cadastrando...' : 'Finalizar Cadastro'}
              </button>
            </form>
          </div>
        </div>
      </main>
    </div>
  )
}

export default ClientPage