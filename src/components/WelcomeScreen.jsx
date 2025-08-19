import React from "react";
import "./WelcomeScreen.css";
import logo from "../img/logo2.png"; // Import your logo image
import agenda from "../img/agenda.jpg"; // Import your agenda image

const WelcomeScreen = ({ onProfessionalClick, onLoginClick }) => {
  return (
    <div className="welcome-screen">
      {/* Header */}
      <header>
        <section className="box-header">
          <div className="logo-container">
            <img className="logo" src={logo} alt="" />
            <h1>SGS+</h1>
          </div>
          <nav>
            <button className="button-login" onClick={onLoginClick}>
              Entrar
            </button>
            <button className="button-cadastro" onClick={onProfessionalClick}>
              Cadastrar-se
            </button>
          </nav>
        </section>
      </header>

      {/* Main Content */}
      <main className="main-box">
        <section className="hero">
          <div className="hero-container">
            <div className="hero-grid">
              <div className="hero-text">
                <h2 className="hero-title">
                  Gerencie seus <span className="accent">serviços</span> de
                  forma profissional
                </h2>
                <p>
                  A plataforma completa para profissionais que querem organizar
                  agendamentos, gerenciar clientes e crescer seus negócios com
                  eficiência.
                </p>

                <div className="hero-buttons">
                  <button
                    className="btn btn-primary"
                    onClick={onProfessionalClick}
                  >
                    <span className="button-text">
                      Cadastrar-se como Profissional
                      <br />
                      Registre seus serviços e comece a atender
                    </span>
                  </button>

                  <button className="btn btn-outline" onClick={onLoginClick}>
                    <span className="button-text">
                      Já tenho cadastro
                      <br />
                      Fazer login
                    </span>
                  </button>
                </div>
              </div>
            </div>
          </div>
        </section>
        <div>
          <img className="banner" src={agenda} alt="" />
        </div>
      </main>
    </div>
  );
};

export default WelcomeScreen;
