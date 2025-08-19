import React, { useState } from "react";
import "./ProfessionalLogin.css";

const ProfessionalLogin = ({ onBack, onLoginSuccess }) => {
  const [loginData, setLoginData] = useState({
    email: "",
    password: "",
  });
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState("");

  const handleInputChange = (e) => {
    const { name, value } = e.target;
    setLoginData((prev) => ({
      ...prev,
      [name]: value,
    }));
    // Limpar erro quando usuário começar a digitar
    if (error) setError("");
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setIsLoading(true);
    setError("");

    // Simular autenticação
    setTimeout(() => {
      setIsLoading(false);
      // Simular login bem-sucedido (em produção, validar com backend)
      if (loginData.email && loginData.password) {
        onLoginSuccess({
          name: "João Silva", // Dados simulados
          email: loginData.email,
        });
      } else {
        setError("Por favor, preencha todos os campos");
      }
    }, 1500);
  };

  return (
    <div className="professional-login">
      <header className="header">
        <div className="container">
          <h1 className="logo">SGS+</h1>
          <button className="back-button" onClick={onBack}>
            ← Voltar
          </button>
        </div>
      </header>

      <main className="main-content">
        <div className="container">
          <div className="login-content">
            <div className="login-header">
              <h2 className="login-title">Login Profissional</h2>
              <p className="login-subtitle">
                Acesse sua conta para gerenciar seus agendamentos
              </p>
            </div>

            <form className="login-form" onSubmit={handleSubmit}>
              {error && <div className="error-message">{error}</div>}

              <div className="form-group">
                <label htmlFor="email">E-mail</label>
                <input
                  type="email"
                  id="email"
                  name="email"
                  value={loginData.email}
                  onChange={handleInputChange}
                  required
                  placeholder="Digite seu e-mail"
                  disabled={isLoading}
                />
              </div>

              <div className="form-group">
                <label htmlFor="password">Senha</label>
                <input
                  type="password"
                  id="password"
                  name="password"
                  value={loginData.password}
                  onChange={handleInputChange}
                  required
                  placeholder="Digite sua senha"
                  disabled={isLoading}
                />
              </div>

              <button
                type="submit"
                className="login-button"
                disabled={isLoading}
              >
                {isLoading ? "Entrando..." : "Entrar"}
              </button>

              <div className="login-footer">
                <p>
                  Não tem uma conta?{" "}
                  <button
                    type="button"
                    className="link-button"
                    onClick={onBack}
                  >
                    Cadastre-se aqui
                  </button>
                </p>
              </div>
            </form>
          </div>
        </div>
      </main>
    </div>
  );
};

export default ProfessionalLogin;
