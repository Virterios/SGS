import React from 'react'
import './WelcomeScreen.css'

const WelcomeScreen = ({ onProfessionalClick, onLoginClick }) => {
  return (
    <div className="welcome-screen">
      {/* Header */}
      <header className="header">
        <div className="logo-container">
          <h1 className="logo">SGS+</h1>
        </div>
      </header>

      {/* Main Content */}
      <main className="main-content">
        <div className="container">
          <div className="welcome-content">
            <h2 className="welcome-title">Seja bem vindo ao SGS</h2>
            <p className="welcome-subtitle">
              Uma plataforma para agendamentos e<br />
              gerenciamento de serviços
            </p>

            <div className="cta-section">
              <h3 className="cta-title">Acesso para Profissionais</h3>
              
              <div className="button-group">
                <button className="cta-button primary" onClick={onProfessionalClick}>
                  <span className="button-text">
                    Cadastrar-se como Profissional<br />
                    Registre seus serviços e comece a atender
                  </span>
                </button>
                
                <button className="cta-button secondary" onClick={onLoginClick}>
                  <span className="button-text">
                    Já tenho cadastro<br />
                    Fazer login
                  </span>
                </button>
              </div>
            </div>
          </div>
        </div>
      </main>
    </div>
  )
}

export default WelcomeScreen