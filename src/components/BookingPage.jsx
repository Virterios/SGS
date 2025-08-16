import React, { useState, useEffect } from 'react'
import './BookingPage.css'

const BookingPage = ({ onBookingComplete }) => {
  const [currentStep, setCurrentStep] = useState(1)
  const [selectedDate, setSelectedDate] = useState(null)
  const [selectedTime, setSelectedTime] = useState(null)
  const [selectedService, setSelectedService] = useState(null)
  const [clientInfo, setClientInfo] = useState({
    name: '',
    phone: '',
    email: ''
  })
  const [currentMonth, setCurrentMonth] = useState(new Date())
  const [availableServices, setAvailableServices] = useState([])
  const [availableTimes, setAvailableTimes] = useState([])
  const [isLoading, setIsLoading] = useState(false)

  // Simular serviços disponíveis
  useEffect(() => {
    const mockServices = [
      { id: 1, name: 'Corte de Cabelo', price: 50, duration: 45 },
      { id: 2, name: 'Barba', price: 25, duration: 30 },
      { id: 3, name: 'Escova', price: 35, duration: 60 },
      { id: 4, name: 'Corte + Barba', price: 70, duration: 75 }
    ]
    setAvailableServices(mockServices)
  }, [])

  // Gerar horários disponíveis para uma data
  const generateAvailableTimes = (date) => {
    const times = []
    const startHour = 9 // 9:00
    const endHour = 18 // 18:00
    
    for (let hour = startHour; hour < endHour; hour++) {
      for (let minute of [0, 30]) {
        const timeString = `${hour.toString().padStart(2, '0')}:${minute.toString().padStart(2, '0')}`
        
        // Simular alguns horários ocupados aleatoriamente
        const isOccupied = Math.random() < 0.3
        
        times.push({
          time: timeString,
          available: !isOccupied
        })
      }
    }
    
    return times
  }

  // Atualizar horários quando a data for selecionada
  useEffect(() => {
    if (selectedDate) {
      const times = generateAvailableTimes(selectedDate)
      setAvailableTimes(times)
    }
  }, [selectedDate])

  // Funções do calendário
  const getDaysInMonth = (date) => {
    return new Date(date.getFullYear(), date.getMonth() + 1, 0).getDate()
  }

  const getFirstDayOfMonth = (date) => {
    return new Date(date.getFullYear(), date.getMonth(), 1).getDay()
  }

  const isDateDisabled = (day) => {
    const date = new Date(currentMonth.getFullYear(), currentMonth.getMonth(), day)
    const today = new Date()
    today.setHours(0, 0, 0, 0)
    
    // Desabilitar datas passadas e domingos
    return date < today || date.getDay() === 0
  }

  const handleDateSelect = (day) => {
    if (isDateDisabled(day)) return
    
    const date = new Date(currentMonth.getFullYear(), currentMonth.getMonth(), day)
    setSelectedDate(date)
    setSelectedTime(null)
    setCurrentStep(2)
  }

  const handleTimeSelect = (time) => {
    if (!time.available) return
    setSelectedTime(time.time)
    setCurrentStep(3)
  }

  const handleServiceSelect = (service) => {
    setSelectedService(service)
    setCurrentStep(4)
  }

  const handleBookingSubmit = async (e) => {
    e.preventDefault()
    
    if (!clientInfo.name || !clientInfo.phone) {
      alert('Por favor, preencha nome e telefone')
      return
    }

    setIsLoading(true)

    // Simular processamento
    setTimeout(() => {
      // Simular envio de WhatsApp
      const message = `Olá ${clientInfo.name}! Seu agendamento foi confirmado:\n\n` +
        `📅 Data: ${selectedDate.toLocaleDateString('pt-BR')}\n` +
        `⏰ Horário: ${selectedTime}\n` +
        `✂️ Serviço: ${selectedService.name}\n` +
        `💰 Valor: R$ ${selectedService.price.toFixed(2)}\n\n` +
        `Aguardamos você! 😊`

      // Simular abertura do WhatsApp
      const whatsappUrl = `https://wa.me/5511999999999?text=${encodeURIComponent(message)}`
      
      setIsLoading(false)
      
      // Mostrar confirmação
      alert('Agendamento realizado com sucesso! Você será redirecionado para o WhatsApp para confirmação.')
      
      // Abrir WhatsApp (em produção)
      // window.open(whatsappUrl, '_blank')
      
      if (onBookingComplete) {
        onBookingComplete({
          date: selectedDate,
          time: selectedTime,
          service: selectedService,
          client: clientInfo
        })
      }
    }, 2000)
  }

  const formatDate = (date) => {
    return date.toLocaleDateString('pt-BR', {
      weekday: 'long',
      year: 'numeric',
      month: 'long',
      day: 'numeric'
    })
  }

  const renderCalendar = () => {
    const daysInMonth = getDaysInMonth(currentMonth)
    const firstDay = getFirstDayOfMonth(currentMonth)
    const days = []
    
    // Dias vazios no início
    for (let i = 0; i < firstDay; i++) {
      days.push(<div key={`empty-${i}`} className="calendar-day empty"></div>)
    }
    
    // Dias do mês
    for (let day = 1; day <= daysInMonth; day++) {
      const isDisabled = isDateDisabled(day)
      const isSelected = selectedDate && 
        selectedDate.getDate() === day && 
        selectedDate.getMonth() === currentMonth.getMonth()
      
      days.push(
        <div
          key={day}
          className={`calendar-day ${
            isDisabled ? 'disabled' : 'available'
          } ${isSelected ? 'selected' : ''}`}
          onClick={() => handleDateSelect(day)}
        >
          {day}
        </div>
      )
    }
    
    return days
  }

  const renderStepContent = () => {
    switch (currentStep) {
      case 1:
        return (
          <div className="step-content">
            <h2>Selecione uma Data</h2>
            <div className="calendar-container">
              <div className="calendar-header">
                <button 
                  className="nav-btn"
                  onClick={() => setCurrentMonth(new Date(currentMonth.getFullYear(), currentMonth.getMonth() - 1))}
                >
                  ‹
                </button>
                <h3>
                  {currentMonth.toLocaleDateString('pt-BR', { month: 'long', year: 'numeric' })}
                </h3>
                <button 
                  className="nav-btn"
                  onClick={() => setCurrentMonth(new Date(currentMonth.getFullYear(), currentMonth.getMonth() + 1))}
                >
                  ›
                </button>
              </div>
              
              <div className="calendar-weekdays">
                {['Dom', 'Seg', 'Ter', 'Qua', 'Qui', 'Sex', 'Sáb'].map(day => (
                  <div key={day} className="weekday">{day}</div>
                ))}
              </div>
              
              <div className="calendar-grid">
                {renderCalendar()}
              </div>
            </div>
          </div>
        )
      
      case 2:
        return (
          <div className="step-content">
            <h2>Selecione um Horário</h2>
            <p className="selected-date">Data selecionada: {formatDate(selectedDate)}</p>
            
            <div className="times-grid">
              {availableTimes.map((timeSlot, index) => (
                <button
                  key={index}
                  className={`time-slot ${
                    timeSlot.available ? 'available' : 'occupied'
                  } ${selectedTime === timeSlot.time ? 'selected' : ''}`}
                  onClick={() => handleTimeSelect(timeSlot)}
                  disabled={!timeSlot.available}
                >
                  {timeSlot.time}
                </button>
              ))}
            </div>
          </div>
        )
      
      case 3:
        return (
          <div className="step-content">
            <h2>Escolha o Serviço</h2>
            <p className="selected-info">
              {formatDate(selectedDate)} às {selectedTime}
            </p>
            
            <div className="services-grid">
              {availableServices.map(service => (
                <div
                  key={service.id}
                  className={`service-option ${
                    selectedService?.id === service.id ? 'selected' : ''
                  }`}
                  onClick={() => handleServiceSelect(service)}
                >
                  <h3>{service.name}</h3>
                  <p className="service-price">R$ {service.price.toFixed(2)}</p>
                  <p className="service-duration">{service.duration} minutos</p>
                </div>
              ))}
            </div>
          </div>
        )
      
      case 4:
        return (
          <div className="step-content">
            <h2>Confirme seus Dados</h2>
            
            <div className="booking-summary">
              <h3>Resumo do Agendamento</h3>
              <div className="summary-item">
                <span>Data:</span>
                <span>{formatDate(selectedDate)}</span>
              </div>
              <div className="summary-item">
                <span>Horário:</span>
                <span>{selectedTime}</span>
              </div>
              <div className="summary-item">
                <span>Serviço:</span>
                <span>{selectedService.name}</span>
              </div>
              <div className="summary-item">
                <span>Valor:</span>
                <span>R$ {selectedService.price.toFixed(2)}</span>
              </div>
            </div>
            
            <form onSubmit={handleBookingSubmit} className="client-form">
              <h3>Seus Dados</h3>
              
              <div className="form-group">
                <label htmlFor="clientName">Nome Completo *</label>
                <input
                  type="text"
                  id="clientName"
                  value={clientInfo.name}
                  onChange={(e) => setClientInfo({...clientInfo, name: e.target.value})}
                  required
                />
              </div>
              
              <div className="form-group">
                <label htmlFor="clientPhone">Telefone (WhatsApp) *</label>
                <input
                  type="tel"
                  id="clientPhone"
                  value={clientInfo.phone}
                  onChange={(e) => setClientInfo({...clientInfo, phone: e.target.value})}
                  placeholder="(11) 99999-9999"
                  required
                />
              </div>
              
              <div className="form-group">
                <label htmlFor="clientEmail">E-mail (opcional)</label>
                <input
                  type="email"
                  id="clientEmail"
                  value={clientInfo.email}
                  onChange={(e) => setClientInfo({...clientInfo, email: e.target.value})}
                />
              </div>
              
              <button 
                type="submit" 
                className="confirm-btn"
                disabled={isLoading}
              >
                {isLoading ? 'Processando...' : 'Confirmar Agendamento'}
              </button>
            </form>
          </div>
        )
      
      default:
        return null
    }
  }

  return (
    <div className="booking-page">
      <header className="booking-header">
        <h1>Agendar Horário</h1>
      </header>
      
      <div className="booking-container">
        <div className="progress-bar">
          <div className="progress-steps">
            {[1, 2, 3, 4].map(step => (
              <div
                key={step}
                className={`progress-step ${
                  step <= currentStep ? 'active' : ''
                } ${step < currentStep ? 'completed' : ''}`}
              >
                {step}
              </div>
            ))}
          </div>
        </div>
        
        {renderStepContent()}
        
        {currentStep > 1 && (
          <div className="step-navigation">
            <button 
              className="prev-btn"
              onClick={() => setCurrentStep(currentStep - 1)}
            >
              Voltar
            </button>
          </div>
        )}
      </div>
    </div>
  )
}

export default BookingPage