import React, { useState, useEffect } from 'react'
import './App.css'
import WelcomeScreen from './components/WelcomeScreen'
import ProfessionalPage from './components/ProfessionalPage'
import ProfessionalLogin from './components/ProfessionalLogin'
import ProfessionalDashboard from './components/ProfessionalDashboard'
import BookingPage from './components/BookingPage'

function App() {
  const [currentPage, setCurrentPage] = useState('welcome')
  const [user, setUser] = useState(null)

  // Detectar navegação via hash URL
  useEffect(() => {
    const handleHashChange = () => {
      const hash = window.location.hash.substring(1) // Remove o #
      if (hash === '/booking') {
        setCurrentPage('booking')
      }
    }

    // Verificar hash inicial
    handleHashChange()

    // Escutar mudanças no hash
    window.addEventListener('hashchange', handleHashChange)

    return () => {
      window.removeEventListener('hashchange', handleHashChange)
    }
  }, [])

  const handleProfessionalClick = () => {
    setCurrentPage('professional')
  }

  const handleLoginClick = () => {
    setCurrentPage('professionalLogin')
  }

  const handleBookingComplete = (bookingData) => {
    console.log('Agendamento realizado:', bookingData)
    // Redirecionar para uma página de confirmação ou voltar ao início
    alert('Agendamento realizado com sucesso!')
  }

  const handleBack = () => {
    setCurrentPage('welcome')
  }

  const handleGoToLogin = () => {
    setCurrentPage('professionalLogin')
  }

  const handleLoginSuccess = (userData) => {
    setUser(userData)
    setCurrentPage('dashboard')
  }

  const handleLogout = () => {
    setUser(null)
    setCurrentPage('welcome')
  }

  return (
    <div className="App">
      {currentPage === 'welcome' && (
        <WelcomeScreen 
          onProfessionalClick={handleProfessionalClick}
          onLoginClick={handleLoginClick}
        />
      )}
      {currentPage === 'professional' && (
        <ProfessionalPage 
          onBack={handleBack}
          onGoToLogin={handleGoToLogin}
        />
      )}
      {currentPage === 'booking' && (
        <BookingPage 
          onBookingComplete={handleBookingComplete}
        />
      )}
      {currentPage === 'professionalLogin' && (
        <ProfessionalLogin 
          onBack={handleBack}
          onLoginSuccess={handleLoginSuccess}
        />
      )}
      {currentPage === 'dashboard' && user && (
        <ProfessionalDashboard 
          user={user}
          onLogout={handleLogout}
        />
      )}
    </div>
  )
}

export default App