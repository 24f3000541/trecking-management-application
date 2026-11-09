<template>
    <div class="dashboard">
      <header class="dashboard-header">
        <div>
          <p class="eyebrow">OVERVIEW</p>
          <h1>Admin Dashboard</h1>
          <p class="subtitle">
            Monitor your trekking platform at a glance.
          </p>
        </div>
  
        <button
          type="button"
          class="refresh-button"
          @click="loadDashboard"
          :disabled="loading"
        >
          <i class="bi bi-arrow-clockwise"></i>
          {{ loading ? 'Refreshing...' : 'Refresh' }}
        </button>
      </header>
  
      <div v-if="error" class="error-message" role="alert">
        <i class="bi bi-exclamation-circle"></i>
        <span>{{ error }}</span>
  
        <button type="button" @click="loadDashboard">
          Try again
        </button>
      </div>
  
      <section class="stats-grid" aria-label="Platform statistics">
        <article
          v-for="item in statCards"
          :key="item.key"
          class="stat-card"
        >
          <div class="stat-top">
            <div class="stat-icon" :class="item.iconClass">
              <i :class="item.icon"></i>
            </div>
  
            <span class="stat-label">{{ item.label }}</span>
          </div>
  
          <h2 class="stat-value">
            {{ loading || error ? '—' : formatCount(stats[item.key]) }}
          </h2>
  
          <p class="stat-description">
            {{ item.description }}
          </p>
        </article>
      </section>
  
      <div class="dashboard-footer">
        <i class="bi bi-database-check"></i>
        Statistics are fetched from your application database.
      </div>
    </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import api from '@/services/api'
const loading=ref(false)
const error=ref('')
const stats=ref({
    total_users: 0,
    total_treks: 0,
    total_bookings: 0,
    total_staff: 0
})
const statCards = [
  {
    key: 'total_users',
    label: 'Total Users',
    description: 'Registered trekkers',
    icon: 'bi bi-people-fill',
    iconClass: 'users-icon'
  },
  {
    key: 'total_treks',
    label: 'Total Treks',
    description: 'Trekking routes and events',
    icon: 'bi bi-signpost-split-fill',
    iconClass: 'treks-icon'
  },
  {
    key: 'total_staff',
    label: 'Total Staff',
    description: 'Registered trekking staff',
    icon: 'bi bi-person-badge-fill',
    iconClass: 'staff-icon'
  },
  {
    key: 'total_bookings',
    label: 'Total Bookings',
    description: 'All booking records',
    icon: 'bi bi-calendar-check-fill',
    iconClass: 'bookings-icon'
  }
]
function formatCount(value){
    return new Intl.NumberFormat().format(value)
}
async function loadDashboard(){
    loading.value=true
    error.value=''
    try{
        const response = await api.get('/admin/dashboard')
        const data=response.data.stats
        if(!data){
            throw new Error('Dashboard statistics were not returned by the server.')
        } else{
            stats.value = {
            total_users: Number(data.total_users ?? 0),
            total_treks: Number(data.total_treks ?? 0),
            total_staff: Number(data.total_staff ?? 0),
            total_bookings: Number(data.total_bookings ?? 0)
            }
        }
    } catch(err){
        error.value=err.response?.data?.message || err.message || 'An error occurred while fetching dashboard statistics.'
    } finally{
        loading.value=false
    }
}
onMounted(()=>{
    loadDashboard()
})
</script>

<style scoped>
.dashboard {
  padding: 35px;
  min-height: 100%;
  background: #f8fafc;
}

.dashboard-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  flex-wrap: wrap;
  gap: 20px;
  margin-bottom: 32px;
}

.eyebrow {
  margin-bottom: 8px;
  color: #16a34a;
  font-size: 12px;
  font-weight: 700;
  letter-spacing: 1.5px;
}

.dashboard-header h1 {
  margin: 0;
  color: #111827;
  font-size: 30px;
  font-weight: 750;
}

.subtitle {
  margin: 9px 0 0;
  color: #6b7280;
  font-size: 15px;
}

.refresh-button {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 9px;
  padding: 11px 17px;
  border: 1px solid #d1d5db;
  border-radius: 10px;
  background: #fff;
  color: #374151;
  font: inherit;
  font-size: 14px;
  font-weight: 600;
  cursor: pointer;
  transition: background 0.2s ease;
}

.refresh-button:hover:not(:disabled) {
  background: #f3f4f6;
}

.refresh-button:disabled {
  opacity: 0.65;
  cursor: wait;
}

.stats-grid {
  display: grid;
  grid-template-columns: repeat(4, minmax(0, 1fr));
  gap: 22px;
}

.stat-card {
  min-width: 0;
  padding: 25px;
  background: #fff;
  border: 1px solid #e5e7eb;
  border-radius: 16px;
  box-shadow: 0 5px 18px rgba(15, 23, 42, 0.04);
  transition: transform 0.2s ease, box-shadow 0.2s ease;
}

.stat-card:hover {
  transform: translateY(-3px);
  box-shadow: 0 10px 25px rgba(15, 23, 42, 0.08);
}

.stat-top {
  display: flex;
  align-items: center;
  gap: 12px;
  margin-bottom: 25px;
}

.stat-icon {
  display: flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
  width: 46px;
  height: 46px;
  border-radius: 12px;
  font-size: 21px;
}

.users-icon {
  background: #dcfce7;
  color: #15803d;
}

.treks-icon {
  background: #dbeafe;
  color: #1d4ed8;
}

.staff-icon {
  background: #f3e8ff;
  color: #7e22ce;
}

.bookings-icon {
  background: #ffedd5;
  color: #c2410c;
}

.stat-label {
  color: #4b5563;
  font-size: 14px;
  font-weight: 600;
}

.stat-value {
  margin: 0 0 8px;
  color: #111827;
  font-size: 34px;
  font-weight: 750;
  overflow-wrap: anywhere;
}

.stat-description {
  margin: 0;
  color: #9ca3af;
  font-size: 13px;
}

.error-message {
  display: flex;
  align-items: center;
  gap: 12px;
  margin-bottom: 22px;
  padding: 15px;
  border: 1px solid #fecaca;
  border-radius: 10px;
  background: #fef2f2;
  color: #b91c1c;
  font-size: 14px;
}

.error-message span {
  flex: 1;
}

.error-message button {
  padding: 6px 10px;
  border: 1px solid #fecaca;
  border-radius: 7px;
  background: #fff;
  color: #991b1b;
  cursor: pointer;
}

.dashboard-footer {
  display: flex;
  align-items: center;
  gap: 9px;
  margin-top: 28px;
  color: #6b7280;
  font-size: 13px;
}

.dashboard-footer i {
  color: #16a34a;
  font-size: 17px;
}

@media (max-width: 1150px) {
  .stats-grid {
    grid-template-columns: repeat(2, minmax(0, 1fr));
  }
}

@media (max-width: 700px) {
  .dashboard {
    padding: 22px 16px;
  }

  .dashboard-header h1 {
    font-size: 25px;
  }

  .stats-grid {
    grid-template-columns: 1fr;
    gap: 16px;
  }

  .stat-card {
    padding: 21px;
  }
}
</style>