import React, { useState, useEffect } from 'react'
import './ProfessionalDashboard.css'

const ProfessionalDashboard = ({ user, onLogout }) => {
  const [activeSection, setActiveSection] = useState('dashboard')
  const [sidebarOpen, setSidebarOpen] = useState(false)
  const [dashboardData, setDashboardData] = useState({
    todayAppointments: [],
    monthlyRevenue: 0,
    todayServicesCount: 0,
    totalClients: 0
  })
  const [services, setServices] = useState([])
  const [showServiceForm, setShowServiceForm] = useState(false)
  const [editingService, setEditingService] = useState(null)
  const [serviceForm, setServiceForm] = useState({
    name: '',
    price: '',
    duration: ''
  })

  // Simular dados do dashboard
  useEffect(() => {
    // Simular carregamento de dados
    const mockData = {
      todayAppointments: [
        {
          id: 1,
          clientName: 'Maria Silva',
          service: 'Corte de Cabelo',
          time: '09:00',
          status: 'confirmado',
          price: 50
        },
        {
          id: 2,
          clientName: 'João Santos',
          service: 'Barba',
          time: '10:30',
          status: 'confirmado',
          price: 25
        },
        {
          id: 3,
          clientName: 'Ana Costa',
          service: 'Escova',
          time: '14:00',
          status: 'pendente',
          price: 35
        },
        {
          id: 4,
          clientName: 'Pedro Lima',
          service: 'Corte + Barba',
          time: '16:00',
          status: 'confirmado',
          price: 70
        }
      ],
      monthlyRevenue: 2850.00,
      todayServicesCount: 4,
      totalClients: 127
    }
    setDashboardData(mockData)

    // Simular serviços existentes
    const mockServices = [
      { id: 1, name: 'Corte de Cabelo', price: 50, duration: 45 },
      { id: 2, name: 'Barba', price: 25, duration: 30 },
      { id: 3, name: 'Escova', price: 35, duration: 60 },
      { id: 4, name: 'Corte + Barba', price: 70, duration: 75 }
    ]
    setServices(mockServices)
  }, [])

  const getCurrentDate = () => {
    const today = new Date()
    return today.toLocaleDateString('pt-BR', {
      weekday: 'long',
      year: 'numeric',
      month: 'long',
      day: 'numeric'
    })
  }

  const getStatusColor = (status) => {
    switch (status) {
      case 'confirmado': return '#4CAF50'
      case 'pendente': return '#FF9800'
      case 'cancelado': return '#f44336'
      default: return '#9E9E9E'
    }
  }

  // Funções para gerenciar serviços
  const handleServiceSubmit = (e) => {
    e.preventDefault()
    
    if (!serviceForm.name || !serviceForm.price || !serviceForm.duration) {
      alert('Por favor, preencha todos os campos')
      return
    }

    if (editingService) {
      // Editar serviço existente
      setServices(services.map(service => 
        service.id === editingService.id 
          ? { ...service, ...serviceForm, price: parseFloat(serviceForm.price), duration: parseInt(serviceForm.duration) }
          : service
      ))
    } else {
      // Adicionar novo serviço
      const newService = {
        id: Date.now(),
        name: serviceForm.name,
        price: parseFloat(serviceForm.price),
        duration: parseInt(serviceForm.duration)
      }
      setServices([...services, newService])
    }

    // Resetar formulário
    setServiceForm({ name: '', price: '', duration: '' })
    setShowServiceForm(false)
    setEditingService(null)
  }

  const handleEditService = (service) => {
    setEditingService(service)
    setServiceForm({
      name: service.name,
      price: service.price.toString(),
      duration: service.duration.toString()
    })
    setShowServiceForm(true)
  }

  const handleDeleteService = (serviceId) => {
    if (window.confirm('Tem certeza que deseja excluir este serviço?')) {
      setServices(services.filter(service => service.id !== serviceId))
    }
  }

  const handleCancelServiceForm = () => {
    setServiceForm({ name: '', price: '', duration: '' })
    setShowServiceForm(false)
    setEditingService(null)
  }

  const renderDashboardContent = () => {
    switch (activeSection) {
      case 'dashboard':
        return (
          <div className="dashboard-content">
            <div className="dashboard-header">
              <h2>Dashboard</h2>
              <p className="current-date">{getCurrentDate()}</p>
            </div>

            {/* Cards de Estatísticas */}
            <div className="stats-grid">
              <div className="stat-card">
                <div className="stat-icon">📅</div>
                <div className="stat-info">
                  <div className="stat-number">{dashboardData.todayServicesCount}</div>
                  <div className="stat-label">Serviços Hoje</div>
                </div>
              </div>
              <div className="stat-card">
                <div className="stat-icon">💰</div>
                <div className="stat-info">
                  <div className="stat-number">R$ {dashboardData.monthlyRevenue.toFixed(2)}</div>
                  <div className="stat-label">Faturamento Mensal</div>
                </div>
              </div>
              <div className="stat-card">
                <div className="stat-icon">👥</div>
                <div className="stat-info">
                  <div className="stat-number">{dashboardData.totalClients}</div>
                  <div className="stat-label">Total de Clientes</div>
                </div>
              </div>
            </div>

            <div className="stats-sidebar">
              <div className="stat-card">
                <div className="stat-icon">📊</div>
                <div className="stat-info">
                  <div className="stat-number">85%</div>
                  <div className="stat-label">Taxa de Ocupação</div>
                </div>
              </div>
              <div className="stat-card">
                <div className="stat-icon">⭐</div>
                <div className="stat-info">
                  <div className="stat-number">4.8</div>
                  <div className="stat-label">Avaliação Média</div>
                </div>
              </div>
            </div>

            <div className="dashboard-lower-section">
              <div className="dashboard-main-content">
                {/* Agendamentos de Hoje */}
                <div className="appointments-section">
                  <div className="appointments-header">
                    <h3>Agendamentos de Hoje</h3>
                    <div className="booking-link-section">
                      <label>Link de Agendamento:</label>
                      <div className="link-container">
                        <input 
                          type="text" 
                          value={`${window.location.origin}/#/booking`}
                          readOnly 
                          className="booking-link-input"
                        />
                        <button 
                          className="copy-link-btn"
                          onClick={() => {
                            navigator.clipboard.writeText(`${window.location.origin}/#/booking`)
                            alert('Link copiado para a área de transferência!')
                          }}
                        >
                          📋 Copiar
                        </button>
                      </div>
                    </div>
                  </div>
                  <div className="appointments-list">
                    {dashboardData.todayAppointments.map(appointment => (
                      <div key={appointment.id} className="appointment-card">
                        <div className="appointment-time">
                          <span className="time">{appointment.time}</span>
                        </div>
                        <div className="appointment-info">
                          <h4>{appointment.clientName}</h4>
                          <p>{appointment.service}</p>
                        </div>
                        <div className="appointment-status">
                          <span 
                            className="status-badge"
                            style={{ backgroundColor: getStatusColor(appointment.status) }}
                          >
                            {appointment.status}
                          </span>
                          <span className="price">R$ {appointment.price}</span>
                        </div>
                      </div>
                    ))}
                  </div>
                </div>
              </div>
              
              <div className="stats-sidebar stats-sidebar-desktop">
                <div className="stat-card">
                  <div className="stat-icon">📊</div>
                  <div className="stat-info">
                    <div className="stat-number">85%</div>
                    <div className="stat-label">Taxa de Ocupação</div>
                  </div>
                </div>
                <div className="stat-card">
                  <div className="stat-icon">⭐</div>
                  <div className="stat-info">
                    <div className="stat-number">4.8</div>
                    <div className="stat-label">Avaliação Média</div>
                  </div>
                </div>
              </div>
            </div>
          </div>
        )
      case 'appointments':
        return (
          <div className="dashboard-content">
            <h2>Todos os Agendamentos</h2>
            <p>Aqui você verá todos os seus agendamentos.</p>
          </div>
        )
      case 'clients':
        return (
          <div className="dashboard-content">
            <h2>Clientes</h2>
            <p>Gerencie seus clientes aqui.</p>
          </div>
        )
      case 'services':
        return (
          <div className="dashboard-content">
            <div className="services-header">
              <h2>Gerenciar Serviços</h2>
              <button 
                className="add-service-btn"
                onClick={() => setShowServiceForm(true)}
              >
                + Adicionar Serviço
              </button>
            </div>

            {showServiceForm && (
              <div className="service-form-overlay">
                <div className="service-form-modal">
                  <div className="service-form-header">
                    <h3>{editingService ? 'Editar Serviço' : 'Novo Serviço'}</h3>
                    <button 
                      className="close-form-btn"
                      onClick={handleCancelServiceForm}
                    >
                      ✕
                    </button>
                  </div>
                  
                  <form onSubmit={handleServiceSubmit} className="service-form">
                    <div className="form-group">
                      <label htmlFor="serviceName">Nome do Serviço</label>
                      <input
                        type="text"
                        id="serviceName"
                        value={serviceForm.name}
                        onChange={(e) => setServiceForm({...serviceForm, name: e.target.value})}
                        placeholder="Ex: Corte de Cabelo"
                        required
                      />
                    </div>
                    
                    <div className="form-group">
                      <label htmlFor="servicePrice">Valor (R$)</label>
                      <input
                        type="number"
                        id="servicePrice"
                        value={serviceForm.price}
                        onChange={(e) => setServiceForm({...serviceForm, price: e.target.value})}
                        placeholder="Ex: 50.00"
                        min="0"
                        step="0.01"
                        required
                      />
                    </div>
                    
                    <div className="form-group">
                      <label htmlFor="serviceDuration">Tempo Estimado (minutos)</label>
                      <input
                        type="number"
                        id="serviceDuration"
                        value={serviceForm.duration}
                        onChange={(e) => setServiceForm({...serviceForm, duration: e.target.value})}
                        placeholder="Ex: 45"
                        min="1"
                        required
                      />
                    </div>
                    
                    <div className="form-actions">
                      <button type="button" onClick={handleCancelServiceForm} className="cancel-btn">
                        Cancelar
                      </button>
                      <button type="submit" className="save-btn">
                        {editingService ? 'Salvar Alterações' : 'Adicionar Serviço'}
                      </button>
                    </div>
                  </form>
                </div>
              </div>
            )}

            <div className="services-list">
              {services.length === 0 ? (
                <div className="empty-services">
                  <p>Nenhum serviço cadastrado ainda.</p>
                  <p>Clique em "Adicionar Serviço" para começar.</p>
                </div>
              ) : (
                <div className="services-grid">
                  {services.map(service => (
                    <div key={service.id} className="service-card">
                      <div className="service-info">
                        <h3>{service.name}</h3>
                        <div className="service-details">
                          <span className="service-price">R$ {service.price.toFixed(2)}</span>
                          <span className="service-duration">{service.duration} min</span>
                        </div>
                      </div>
                      <div className="service-actions">
                        <button 
                          className="edit-btn"
                          onClick={() => handleEditService(service)}
                          title="Editar serviço"
                        >
                          ✏️
                        </button>
                        <button 
                          className="delete-btn"
                          onClick={() => handleDeleteService(service.id)}
                          title="Excluir serviço"
                        >
                          🗑️
                        </button>
                      </div>
                    </div>
                  ))}
                </div>
              )}
            </div>
          </div>
        )
      case 'reports':
        return (
          <div className="dashboard-content">
            <h2>Relatórios</h2>
            <p>Visualize relatórios de faturamento e performance.</p>
          </div>
        )
      default:
        return null
    }
  }

  return (
    <div className="professional-dashboard">
      {/* Sidebar */}
      <aside className={`sidebar ${sidebarOpen ? 'open' : ''}`}>
        <div className="sidebar-header">
          <h2 className="logo">SGS+</h2>
          <button 
            className="sidebar-toggle"
            onClick={() => setSidebarOpen(!sidebarOpen)}
          >
            ✕
          </button>
        </div>

        <div className="user-info">
          <div className="user-avatar">👤</div>
          <div className="user-details">
            <h3>{user.name}</h3>
            <p>{user.email}</p>
          </div>
        </div>

        <nav className="sidebar-nav">
          <button 
            className={`nav-item ${activeSection === 'dashboard' ? 'active' : ''}`}
            onClick={() => setActiveSection('dashboard')}
          >
            <span className="nav-icon">📊</span>
            Dashboard
          </button>
          <button 
            className={`nav-item ${activeSection === 'appointments' ? 'active' : ''}`}
            onClick={() => setActiveSection('appointments')}
          >
            <span className="nav-icon">📅</span>
            Agendamentos
          </button>
          <button 
            className={`nav-item ${activeSection === 'clients' ? 'active' : ''}`}
            onClick={() => setActiveSection('clients')}
          >
            <span className="nav-icon">👥</span>
            Clientes
          </button>
          <button 
            className={`nav-item ${activeSection === 'services' ? 'active' : ''}`}
            onClick={() => setActiveSection('services')}
          >
            <span className="nav-icon">⚙️</span>
            Serviços
          </button>
          <button 
            className={`nav-item ${activeSection === 'reports' ? 'active' : ''}`}
            onClick={() => setActiveSection('reports')}
          >
            <span className="nav-icon">📈</span>
            Relatórios
          </button>
        </nav>

        <div className="sidebar-footer">
          <button className="logout-button" onClick={onLogout}>
            <span className="nav-icon">🚪</span>
            Sair
          </button>
        </div>
      </aside>

      {/* Main Content */}
      <main className="main-content">
        <header className="top-header">
          <button 
            className="mobile-menu-toggle"
            onClick={() => setSidebarOpen(!sidebarOpen)}
          >
            ☰
          </button>
          <h1>Bem-vindo, {user.name}!</h1>
        </header>

        <div className="content-area">
          {renderDashboardContent()}
        </div>
      </main>

      {/* Overlay para mobile */}
      {sidebarOpen && (
        <div 
          className="sidebar-overlay"
          onClick={() => setSidebarOpen(false)}
        ></div>
      )}
    </div>
  )
}

export default ProfessionalDashboard