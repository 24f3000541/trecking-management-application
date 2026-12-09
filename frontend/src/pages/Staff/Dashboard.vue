<template>
    <div class="dashboard">
  
      <!-- Welcome Section -->
      <div class="welcome-card">
  
        <div class="welcome-content">
          <p class="welcome-eyebrow">STAFF WORKSPACE</p>
  
          <h1>
            Welcome, {{ staff.username || 'Trek Leader' }} 👋
          </h1>
  
          <p>
            Here's an overview of your assigned treks and participants.
          </p>
  
          <div class="welcome-meta">
            <span>
              <i class="bi bi-person-badge"></i>
              Trek Staff
            </span>
  
            <span>
              <i class="bi bi-arrow-repeat"></i>
              Auto-refresh every 5 minutes
            </span>
          </div>
        </div>
  
        <div class="date-box">
          <span class="date-label">TODAY</span>
          <h3>{{ currentDate }}</h3>
          <span>{{ currentWeekday }}</span>
        </div>
  
      </div>
  
  
      <!-- Dashboard Toolbar -->
      <div class="dashboard-toolbar">
  
        <div>
          <h2>Dashboard Overview</h2>
  
          <p v-if="lastUpdated">
            Last updated: {{ lastUpdated }}
          </p>
  
          <p v-else>
            Fetching your latest dashboard information...
          </p>
        </div>
  
        <button
          type="button"
          class="refresh-button"
          :disabled="loading || refreshing"
          @click="loadDashboard"
        >
          <i
            class="bi bi-arrow-clockwise"
            :class="{ 'refresh-spinning': refreshing || loading }"
          ></i>
  
          {{ refreshing ? 'Refreshing...' : 'Refresh' }}
        </button>
  
      </div>
  
  
      <!-- Error Message -->
      <div v-if="error" class="error-message" role="alert">
        <i class="bi bi-exclamation-circle-fill"></i>
  
        <span>{{ error }}</span>
  
        <button
          type="button"
          @click="loadDashboard"
        >
          Retry
        </button>
      </div>
  
  
      <!-- Initial Loading State -->
      <div
        v-if="loading && !hasLoaded"
        class="loading-state"
      >
        <i class="bi bi-arrow-repeat loading-icon"></i>
        <p>Loading your assigned treks...</p>
      </div>
  
  
      <template v-else>
  
        <!-- Dashboard Statistics -->
        <section class="stats">
  
          <div class="stat-card">
            <div class="stat-icon treks-icon">
              <i class="bi bi-map-fill"></i>
            </div>
  
            <div class="stat-info">
              <h2>{{ summary.total_treks }}</h2>
              <p>Assigned Treks</p>
            </div>
          </div>
  
  
          <div class="stat-card">
            <div class="stat-icon users-icon">
              <i class="bi bi-people-fill"></i>
            </div>
  
            <div class="stat-info">
              <h2>{{ summary.registered_users }}</h2>
              <p>Registered Users</p>
            </div>
          </div>
  
  
          <div class="stat-card">
            <div class="stat-icon participants-icon">
              <i class="bi bi-person-check-fill"></i>
            </div>
  
            <div class="stat-info">
              <h2>{{ summary.total_participants }}</h2>
              <p>Total Participants</p>
            </div>
          </div>
  
  
          <div class="stat-card">
            <div class="stat-icon open-icon">
              <i class="bi bi-check2-circle"></i>
            </div>
  
            <div class="stat-info">
              <h2>{{ summary.open_treks }}</h2>
              <p>Open Treks</p>
            </div>
          </div>
  
        </section>
  
  
        <!-- Today's and Ongoing Treks -->
        <section class="section">
  
          <div class="section-heading">
            <div>
              <h2>Today's & Ongoing Treks</h2>
              <p>
                Treks assigned to you whose scheduled date range includes today.
              </p>
            </div>
  
            <span class="section-count">
              {{ todayTreks.length }} treks
            </span>
          </div>
  
  
          <div
            v-if="todayTreks.length"
            class="today-trek-list"
          >
  
            <div
              v-for="trek in todayTreks"
              :key="trek.id"
              class="today-trek-card"
            >
  
              <div class="today-trek-icon">
                <i class="bi bi-compass-fill"></i>
              </div>
  
              <div class="today-trek-info">
                <div class="trek-title-row">
                  <h3>{{ trek.name }}</h3>
  
                  <span
                    class="status-badge"
                    :class="statusClass(trek.status)"
                  >
                    {{ trek.status }}
                  </span>
                </div>
  
                <p>
                  <i class="bi bi-geo-alt-fill"></i>
                  {{ trek.location }}
                </p>
  
                <div class="today-trek-meta">
                  <span>
                    <i class="bi bi-calendar3"></i>
                    {{ formatDateRange(trek.start_date, trek.end_date) }}
                  </span>
  
                  <span>
                    <i class="bi bi-people"></i>
                    {{ trek.registered_users }} registered users
                  </span>
  
                  <span>
                    <i class="bi bi-person-check"></i>
                    {{ trek.total_participants }} participants
                  </span>
                </div>
              </div>
  
            </div>
  
          </div>
  
  
          <div v-else class="empty-card">
            <i class="bi bi-calendar-check"></i>
            <h3>No treks scheduled for today</h3>
            <p>
              Your assigned trek schedule will appear here when a trek's
              date range includes today.
            </p>
          </div>
  
        </section>
  
  
        <!-- All Assigned Treks -->
        <section class="section">
  
          <div class="section-heading">
            <div>
              <h2>All Assigned Treks</h2>
              <p>
                Trekking events assigned to you by the Admin.
              </p>
            </div>
  
            <span class="section-count">
              {{ treks.length }} assigned
            </span>
          </div>
  
  
          <!-- No Assigned Treks -->
          <div v-if="!treks.length" class="empty-card">
            <i class="bi bi-map"></i>
            <h3>No treks assigned yet</h3>
            <p>
              Treks assigned to your staff account will appear here.
              Please contact the Admin if you are expecting an assignment.
            </p>
          </div>
  
  
          <!-- Trek Cards -->
          <div v-else class="trek-grid">
  
            <div
              v-for="trek in treks"
              :key="trek.id"
              class="trek-card"
            >
  
              <!-- Card Header -->
              <div class="trek-card-header">
  
                <div class="trek-card-icon">
                  <i class="bi bi-geo-alt-fill"></i>
                </div>
  
                <span
                  class="status-badge"
                  :class="statusClass(trek.status)"
                >
                  {{ trek.status }}
                </span>
  
              </div>
  
  
              <!-- Trek Information -->
              <div class="trek-info">
  
                <p class="trek-id">
                  TREK #{{ trek.id }}
                </p>
  
                <h3>{{ trek.name }}</h3>
  
                <p class="trek-location">
                  <i class="bi bi-geo-alt"></i>
                  {{ trek.location }}
                </p>
  
                <div class="trek-tags">
                  <span>
                    <i class="bi bi-speedometer2"></i>
                    {{ trek.difficulty }}
                  </span>
  
                  <span>
                    <i class="bi bi-clock"></i>
                    {{ formatDuration(trek.duration) }}
                  </span>
                </div>
  
  
                <!-- Trek Dates -->
                <div class="trek-date">
                  <i class="bi bi-calendar3"></i>
  
                  <span>
                    {{ formatDateRange(trek.start_date, trek.end_date) }}
                  </span>
                </div>
  
  
                <div class="card-divider"></div>
  
  
                <!-- Participant Statistics -->
                <div class="participant-stats">
  
                  <div>
                    <strong>
                      {{ trek.registered_users }}
                    </strong>
  
                    <span>Registered Users</span>
                  </div>
  
                  <div>
                    <strong>
                      {{ trek.total_participants }}
                    </strong>
  
                    <span>Participants</span>
                  </div>
  
                </div>
  
  
                <!-- Slot Information -->
                <div class="slot-section">
  
                  <div class="slot-heading">
                    <span>Slot Availability</span>
  
                    <strong>
                      {{ trek.available_slots }} / {{ trek.total_slots }}
                    </strong>
                  </div>
  
                  <div class="slot-progress">
                    <div
                      class="slot-progress-fill"
                      :style="{
                        width: slotUsagePercent(trek) + '%'
                      }"
                    ></div>
                  </div>
  
                  <div class="slot-footer">
                    <span>
                      {{ Math.max(
                        Number(trek.total_slots || 0) -
                        Number(trek.available_slots || 0),
                        0
                      ) }} slots occupied
                    </span>
  
                    <span>
                      {{ slotUsagePercent(trek) }}%
                    </span>
                  </div>
  
                </div>
  
              </div>
  
            </div>
  
          </div>
  
        </section>
  
  
        <!-- Upcoming Schedule -->
        <section class="section">
  
          <div class="section-heading">
            <div>
              <h2>Upcoming Schedule</h2>
              <p>
                Your next five scheduled treks.
              </p>
            </div>
  
            <span class="section-count">
              {{ upcomingTreks.length }} upcoming
            </span>
          </div>
  
  
          <div class="schedule-card">
  
            <div
              v-if="upcomingTreks.length"
              class="schedule-list"
            >
  
              <div
                v-for="trek in upcomingTreks"
                :key="trek.id"
                class="schedule-item"
              >
  
                <div class="schedule-date">
                  <strong>
                    {{ getDay(trek.start_date) }}
                  </strong>
  
                  <span>
                    {{ getMonth(trek.start_date) }}
                  </span>
                </div>
  
                <div class="schedule-info">
  
                  <h4>{{ trek.name }}</h4>
  
                  <p>
                    <i class="bi bi-geo-alt"></i>
                    {{ trek.location }}
                  </p>
  
                  <span class="schedule-range">
                    {{ formatDateRange(trek.start_date, trek.end_date) }}
                  </span>
  
                </div>
  
                <span
                  class="status-badge schedule-status"
                  :class="statusClass(trek.status)"
                >
                  {{ trek.status }}
                </span>
  
              </div>
  
            </div>
  
  
            <div v-else class="empty-schedule">
              <i class="bi bi-calendar2-check"></i>
              <p>No upcoming treks scheduled currently.</p>
            </div>
  
          </div>
  
        </section>
  
      </template>
  
    </div>
  </template>
  
  
  <script setup>
  import { ref, onMounted, onBeforeUnmount } from 'vue'
  import api from '@/services/api'
  
  
  // ---------------------------------------------------
  // STAFF INFORMATION
  // ---------------------------------------------------
  
  const staff = ref({
    id: null,
    username: 'Trek Leader',
    email: '',
    phone: ''
  })
  
  
  // ---------------------------------------------------
  // DASHBOARD STATES
  // ---------------------------------------------------
  
  const loading = ref(true)
  const refreshing = ref(false)
  const hasLoaded = ref(false)
  const error = ref('')
  
  const lastUpdated = ref('')
  
  
  // ---------------------------------------------------
  // CURRENT DATE
  // ---------------------------------------------------
  
  const currentDate = ref('')
  const currentWeekday = ref('')
  
  
  // ---------------------------------------------------
  // DASHBOARD SUMMARY
  // ---------------------------------------------------
  
  const summary = ref({
    total_treks: 0,
    registered_users: 0,
    total_participants: 0,
    open_treks: 0,
    today_treks: 0,
    upcoming_treks: 0
  })
  
  
  // ---------------------------------------------------
  // TREK DATA
  // ---------------------------------------------------
  
  const treks = ref([])
  const todayTreks = ref([])
  const upcomingTreks = ref([])
  
  
  // ---------------------------------------------------
  // AUTO REFRESH TIMER
  // ---------------------------------------------------
  
  let refreshTimer = null
  
  const REFRESH_INTERVAL = 5 * 60 * 1000
  
  let requestInProgress = false
  
  
  // ---------------------------------------------------
  // UPDATE CURRENT DATE
  // ---------------------------------------------------
  
  function updateCurrentDate() {
    const now = new Date()
  
    currentDate.value = now.toLocaleDateString('en-IN', {
      day: '2-digit',
      month: 'short',
      year: 'numeric'
    })
  
    currentWeekday.value = now.toLocaleDateString('en-IN', {
      weekday: 'long'
    })
  }
  
  
  // ---------------------------------------------------
  // LOAD STAFF DASHBOARD
  // ---------------------------------------------------
  
  async function loadDashboard() {
  
    // Prevent overlapping API requests
    if (requestInProgress) return
  
    requestInProgress = true
  
    if (!hasLoaded.value) {
      loading.value = true
    } else {
      refreshing.value = true
    }
  
    error.value = ''
  
    try {
  
      const response = await api.get('/staff/dashboard')
  
      const data = response.data
  
      // Validate API response
      if (
        !data.staff ||
        !data.summary ||
        !Array.isArray(data.treks)
      ) {
        throw new Error('The server returned an invalid dashboard response.')
      }
  
      // Staff information
      staff.value = data.staff
  
      // Summary statistics
      summary.value = {
        total_treks: data.summary.total_treks || 0,
        registered_users: data.summary.registered_users || 0,
        total_participants: data.summary.total_participants || 0,
        open_treks: data.summary.open_treks || 0,
        today_treks: data.summary.today_treks || 0,
        upcoming_treks: data.summary.upcoming_treks || 0
      }
  
      // Assigned treks
      treks.value = data.treks
  
      // Today's and ongoing treks
      todayTreks.value = Array.isArray(data.today_treks)
        ? data.today_treks
        : []
  
      // Upcoming schedule
      upcomingTreks.value = Array.isArray(data.upcoming_treks)
        ? data.upcoming_treks
        : []
  
      updateCurrentDate()
  
      lastUpdated.value = new Date().toLocaleString('en-IN', {
        day: '2-digit',
        month: 'short',
        year: 'numeric',
        hour: '2-digit',
        minute: '2-digit'
      })
  
      hasLoaded.value = true
  
    } catch (err) {
  
      console.error('Error loading staff dashboard:', err)
  
      error.value =
        err.response?.data?.message ||
        err.message ||
        'Could not load your dashboard. Please try again.'
  
    } finally {
  
      loading.value = false
      refreshing.value = false
  
      requestInProgress = false
  
    }
  }
  
  
  // ---------------------------------------------------
  // FORMAT DATE
  // ---------------------------------------------------
  
  function formatDate(value) {
    if (!value) return '—'
  
    const parts = String(value).slice(0, 10).split('-')
  
    if (parts.length !== 3) return value
  
    const [year, month, day] = parts
  
    return `${day} ${new Date(
      Number(year),
      Number(month) - 1,
      Number(day)
    ).toLocaleString('en-IN', { month: 'short' })} ${year}`
  }
  
  
  // ---------------------------------------------------
  // FORMAT DATE RANGE
  // ---------------------------------------------------
  
  function formatDateRange(startDate, endDate) {
    if (!startDate && !endDate) return 'Dates not available'
  
    if (!startDate) return formatDate(endDate)
  
    if (!endDate) return formatDate(startDate)
  
    return `${formatDate(startDate)} - ${formatDate(endDate)}`
  }
  
  
  // ---------------------------------------------------
  // GET DAY FOR UPCOMING SCHEDULE
  // ---------------------------------------------------
  
  function getDay(value) {
    if (!value) return '--'
  
    return String(value).slice(8, 10)
  }
  
  
  // ---------------------------------------------------
  // GET MONTH FOR UPCOMING SCHEDULE
  // ---------------------------------------------------
  
  function getMonth(value) {
    if (!value) return '---'
  
    const parts = String(value).slice(0, 10).split('-')
  
    if (parts.length !== 3) return '---'
  
    return new Date(
      Number(parts[0]),
      Number(parts[1]) - 1,
      Number(parts[2])
    ).toLocaleString('en-IN', {
      month: 'short'
    }).toUpperCase()
  }
  
  
  // ---------------------------------------------------
  // FORMAT DURATION
  // ---------------------------------------------------
  
  function formatDuration(value) {
    if (
      value === null ||
      value === undefined ||
      value === ''
    ) {
      return '—'
    }
  
    const duration = String(value).trim()
  
    return /days?$/i.test(duration)
      ? duration
      : `${duration} ${duration === '1' ? 'day' : 'days'}`
  }
  
  
  // ---------------------------------------------------
  // STATUS CSS CLASS
  // ---------------------------------------------------
  
  function statusClass(value) {
    return String(value || 'unknown')
      .toLowerCase()
      .replaceAll(' ', '-')
  }
  
  
  // ---------------------------------------------------
  // SLOT USAGE PERCENTAGE
  // ---------------------------------------------------
  
  function slotUsagePercent(trek) {
    const total = Number(trek.total_slots || 0)
    const available = Number(trek.available_slots || 0)
  
    if (total <= 0) return 0
  
    const occupied = Math.max(
      total - available,
      0
    )
  
    const percentage = (occupied / total) * 100
  
    return Math.min(
      Math.max(Math.round(percentage), 0),
      100
    )
  }
  
  
  // ---------------------------------------------------
  // LIFECYCLE
  // ---------------------------------------------------
  
  onMounted(() => {
  
    updateCurrentDate()
  
    // Initial dashboard load
    loadDashboard()
  
    // Automatically refresh every five minutes
    refreshTimer = window.setInterval(() => {
      loadDashboard()
    }, REFRESH_INTERVAL)
  
  })
  
  
  onBeforeUnmount(() => {
  
    // Stop automatic refresh when leaving the page
    if (refreshTimer !== null) {
      window.clearInterval(refreshTimer)
      refreshTimer = null
    }
  
  })
  </script>
  
  
  <style scoped>
  .dashboard {
    min-height: 100%;
    padding: 32px;
    background: #f8fafc;
  }
  
  
  /* Welcome Card */
  .welcome-card {
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 25px;
    margin-bottom: 25px;
    padding: 30px;
    border-radius: 18px;
    background: linear-gradient(135deg, #2ecc71, #27ae60);
    color: #fff;
    box-shadow: 0 8px 22px rgba(34, 197, 94, 0.13);
  }
  
  .welcome-eyebrow {
    margin: 0 0 9px;
    color: rgba(255, 255, 255, 0.8);
    font-size: 11px;
    font-weight: 750;
    letter-spacing: 1.5px;
  }
  
  .welcome-content h1 {
    margin: 0;
    font-size: 29px;
    font-weight: 750;
  }
  
  .welcome-content > p:not(.welcome-eyebrow) {
    margin: 9px 0 0;
    color: rgba(255, 255, 255, 0.9);
    font-size: 14px;
  }
  
  .welcome-meta {
    display: flex;
    flex-wrap: wrap;
    gap: 17px;
    margin-top: 19px;
  }
  
  .welcome-meta span {
    display: inline-flex;
    align-items: center;
    gap: 7px;
    color: rgba(255, 255, 255, 0.9);
    font-size: 12px;
  }
  
  .date-box {
    flex-shrink: 0;
    text-align: right;
  }
  
  .date-label {
    font-size: 11px;
    font-weight: 750;
    letter-spacing: 1.4px;
    opacity: 0.8;
  }
  
  .date-box h3 {
    margin: 7px 0 4px;
    font-size: 23px;
    font-weight: 750;
  }
  
  .date-box > span:last-child {
    font-size: 13px;
    opacity: 0.85;
  }
  
  
  /* Dashboard Toolbar */
  .dashboard-toolbar {
    display: flex;
    justify-content: space-between;
    align-items: center;
    flex-wrap: wrap;
    gap: 15px;
    margin-bottom: 22px;
  }
  
  .dashboard-toolbar h2 {
    margin: 0;
    color: #111827;
    font-size: 19px;
    font-weight: 750;
  }
  
  .dashboard-toolbar p {
    margin: 6px 0 0;
    color: #9ca3af;
    font-size: 11px;
  }
  
  .refresh-button {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    gap: 9px;
    padding: 10px 15px;
    border: 1px solid #d1d5db;
    border-radius: 9px;
    background: #fff;
    color: #374151;
    font-size: 13px;
    font-weight: 650;
    cursor: pointer;
    transition: 0.2s ease;
  }
  
  .refresh-button:hover:not(:disabled) {
    border-color: #22c55e;
    color: #15803d;
    background: #f0fdf4;
  }
  
  button:disabled {
    opacity: 0.6;
    cursor: not-allowed;
  }
  
  .refresh-spinning,
  .loading-icon {
    animation: spin 1s linear infinite;
  }
  
  @keyframes spin {
    to {
      transform: rotate(360deg);
    }
  }
  
  
  /* Error Message */
  .error-message {
    display: flex;
    align-items: center;
    gap: 10px;
    margin-bottom: 22px;
    padding: 13px 16px;
    border: 1px solid #fecaca;
    border-radius: 9px;
    background: #fef2f2;
    color: #b91c1c;
    font-size: 13px;
  }
  
  .error-message span {
    flex: 1;
  }
  
  .error-message button {
    border: none;
    background: transparent;
    color: #991b1b;
    font-weight: 700;
    cursor: pointer;
  }
  
  
  /* Dashboard Statistics */
  .stats {
    display: grid;
    grid-template-columns: repeat(4, minmax(0, 1fr));
    gap: 18px;
    margin-bottom: 35px;
  }
  
  .stat-card {
    display: flex;
    align-items: center;
    gap: 15px;
    min-width: 0;
    padding: 22px;
    border: 1px solid #e5e7eb;
    border-radius: 14px;
    background: #fff;
    box-shadow: 0 5px 18px rgba(15, 23, 42, 0.04);
    transition: 0.2s ease;
  }
  
  .stat-card:hover {
    transform: translateY(-3px);
    box-shadow: 0 9px 22px rgba(15, 23, 42, 0.07);
  }
  
  .stat-icon {
    display: flex;
    align-items: center;
    justify-content: center;
    flex-shrink: 0;
    width: 48px;
    height: 48px;
    border-radius: 12px;
    font-size: 21px;
  }
  
  .treks-icon {
    background: #dcfce7;
    color: #15803d;
  }
  
  .users-icon {
    background: #eff6ff;
    color: #2563eb;
  }
  
  .participants-icon {
    background: #f3e8ff;
    color: #9333ea;
  }
  
  .open-icon {
    background: #fef3c7;
    color: #b45309;
  }
  
  .stat-info h2 {
    margin: 0;
    color: #111827;
    font-size: 27px;
    font-weight: 750;
  }
  
  .stat-info p {
    margin: 5px 0 0;
    color: #6b7280;
    font-size: 12px;
    font-weight: 550;
  }
  
  
  /* Section */
  .section {
    margin-top: 35px;
  }
  
  .section-heading {
    display: flex;
    justify-content: space-between;
    align-items: center;
    flex-wrap: wrap;
    gap: 12px;
    margin-bottom: 19px;
  }
  
  .section-heading h2 {
    margin: 0;
    color: #111827;
    font-size: 19px;
    font-weight: 750;
  }
  
  .section-heading p {
    margin: 6px 0 0;
    color: #6b7280;
    font-size: 12px;
    line-height: 1.5;
  }
  
  .section-count {
    padding: 7px 11px;
    border-radius: 20px;
    background: #f0fdf4;
    color: #15803d;
    font-size: 11px;
    font-weight: 750;
  }
  
  
  /* Today's Trek List */
  .today-trek-list {
    display: grid;
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: 15px;
  }
  
  .today-trek-card {
    display: flex;
    align-items: flex-start;
    gap: 15px;
    min-width: 0;
    padding: 20px;
    border: 1px solid #e5e7eb;
    border-radius: 13px;
    background: #fff;
    box-shadow: 0 5px 18px rgba(15, 23, 42, 0.035);
  }
  
  .today-trek-icon {
    display: flex;
    align-items: center;
    justify-content: center;
    flex-shrink: 0;
    width: 43px;
    height: 43px;
    border-radius: 11px;
    background: #dcfce7;
    color: #15803d;
    font-size: 19px;
  }
  
  .today-trek-info {
    flex: 1;
    min-width: 0;
  }
  
  .trek-title-row {
    display: flex;
    justify-content: space-between;
    align-items: flex-start;
    flex-wrap: wrap;
    gap: 9px;
  }
  
  .trek-title-row h3 {
    margin: 0;
    color: #111827;
    font-size: 15px;
    font-weight: 700;
  }
  
  .today-trek-info > p {
    margin: 8px 0;
    color: #6b7280;
    font-size: 12px;
  }
  
  .today-trek-meta {
    display: flex;
    flex-wrap: wrap;
    gap: 12px;
    margin-top: 13px;
  }
  
  .today-trek-meta span {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    color: #6b7280;
    font-size: 11px;
  }
  
  
  /* Status Badges */
  .status-badge {
    display: inline-flex;
    align-items: center;
    padding: 6px 9px;
    border-radius: 20px;
    font-size: 10px;
    font-weight: 750;
    white-space: nowrap;
  }
  
  .status-badge.open {
    background: #dcfce7;
    color: #15803d;
  }
  
  .status-badge.closed {
    background: #fee2e2;
    color: #b91c1c;
  }
  
  .status-badge.started {
    background: #dbeafe;
    color: #1d4ed8;
  }
  
  .status-badge.completed {
    background: #f3e8ff;
    color: #7e22ce;
  }
  
  .status-badge.pending {
    background: #fef3c7;
    color: #92400e;
  }
  
  .status-badge.unknown,
  .status-badge.cancelled {
    background: #f3f4f6;
    color: #4b5563;
  }
  
  
  /* Trek Grid */
  .trek-grid {
    display: grid;
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: 20px;
  }
  
  .trek-card {
    min-width: 0;
    overflow: hidden;
    border: 1px solid #e5e7eb;
    border-radius: 15px;
    background: #fff;
    box-shadow: 0 5px 18px rgba(15, 23, 42, 0.04);
    transition: 0.2s ease;
  }
  
  .trek-card:hover {
    transform: translateY(-3px);
    box-shadow: 0 9px 24px rgba(15, 23, 42, 0.07);
  }
  
  .trek-card-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 17px 20px;
    background: #f0fdf4;
  }
  
  .trek-card-icon {
    display: flex;
    align-items: center;
    justify-content: center;
    width: 39px;
    height: 39px;
    border-radius: 10px;
    background: #dcfce7;
    color: #15803d;
    font-size: 17px;
  }
  
  .trek-info {
    padding: 20px;
  }
  
  .trek-id {
    margin: 0 0 6px;
    color: #9ca3af;
    font-size: 10px;
    font-weight: 750;
    letter-spacing: 1px;
  }
  
  .trek-info h3 {
    margin: 0;
    color: #111827;
    font-size: 18px;
    font-weight: 750;
  }
  
  .trek-location {
    display: flex;
    align-items: center;
    gap: 7px;
    margin: 9px 0 13px;
    color: #6b7280;
    font-size: 12px;
  }
  
  .trek-tags {
    display: flex;
    flex-wrap: wrap;
    gap: 9px;
    margin-bottom: 14px;
  }
  
  .trek-tags span {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    padding: 6px 9px;
    border-radius: 6px;
    background: #f3f4f6;
    color: #4b5563;
    font-size: 11px;
  }
  
  .trek-date {
    display: flex;
    align-items: flex-start;
    gap: 8px;
    color: #6b7280;
    font-size: 12px;
  }
  
  .trek-date i {
    color: #16a34a;
  }
  
  .card-divider {
    height: 1px;
    margin: 19px 0;
    background: #f1f5f9;
  }
  
  
  /* Participant Stats on Trek Card */
  .participant-stats {
    display: grid;
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: 12px;
  }
  
  .participant-stats > div {
    display: flex;
    flex-direction: column;
    gap: 5px;
  }
  
  .participant-stats strong {
    color: #111827;
    font-size: 22px;
    font-weight: 750;
  }
  
  .participant-stats span {
    color: #6b7280;
    font-size: 11px;
  }
  
  
  /* Slot Availability */
  .slot-section {
    margin-top: 19px;
  }
  
  .slot-heading,
  .slot-footer {
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 10px;
  }
  
  .slot-heading {
    margin-bottom: 9px;
    color: #6b7280;
    font-size: 11px;
  }
  
  .slot-heading strong {
    color: #111827;
    font-size: 12px;
  }
  
  .slot-progress {
    width: 100%;
    height: 7px;
    overflow: hidden;
    border-radius: 10px;
    background: #e5e7eb;
  }
  
  .slot-progress-fill {
    height: 100%;
    border-radius: 10px;
    background: #22c55e;
    transition: width 0.3s ease;
  }
  
  .slot-footer {
    margin-top: 7px;
    color: #9ca3af;
    font-size: 10px;
  }
  
  
  /* Upcoming Schedule */
  .schedule-card {
    padding: 9px 22px;
    border: 1px solid #e5e7eb;
    border-radius: 14px;
    background: #fff;
    box-shadow: 0 5px 18px rgba(15, 23, 42, 0.04);
  }
  
  .schedule-list {
    display: flex;
    flex-direction: column;
  }
  
  .schedule-item {
    display: flex;
    align-items: center;
    gap: 17px;
    padding: 17px 0;
    border-bottom: 1px solid #f1f5f9;
  }
  
  .schedule-item:last-child {
    border-bottom: none;
  }
  
  .schedule-date {
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    flex-shrink: 0;
    width: 58px;
    min-height: 58px;
    border-radius: 11px;
    background: #dcfce7;
    color: #15803d;
  }
  
  .schedule-date strong {
    font-size: 20px;
    font-weight: 750;
  }
  
  .schedule-date span {
    font-size: 10px;
    font-weight: 700;
    text-transform: uppercase;
  }
  
  .schedule-info {
    flex: 1;
    min-width: 0;
  }
  
  .schedule-info h4 {
    margin: 0 0 5px;
    color: #111827;
    font-size: 14px;
    font-weight: 700;
  }
  
  .schedule-info p {
    margin: 0 0 5px;
    color: #6b7280;
    font-size: 11px;
  }
  
  .schedule-range {
    color: #9ca3af;
    font-size: 10px;
  }
  
  .schedule-status {
    flex-shrink: 0;
  }
  
  
  /* Empty States */
  .empty-card,
  .empty-schedule {
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    min-height: 170px;
    padding: 25px;
    border: 1px dashed #d1d5db;
    border-radius: 13px;
    background: #fff;
    color: #9ca3af;
    text-align: center;
  }
  
  .empty-card > i,
  .empty-schedule > i {
    margin-bottom: 11px;
    color: #9ca3af;
    font-size: 29px;
  }
  
  .empty-card h3 {
    margin: 0;
    color: #374151;
    font-size: 15px;
  }
  
  .empty-card p,
  .empty-schedule p {
    max-width: 430px;
    margin: 7px 0 0;
    color: #9ca3af;
    font-size: 12px;
    line-height: 1.5;
  }
  
  
  /* Loading State */
  .loading-state {
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    min-height: 300px;
    color: #9ca3af;
  }
  
  .loading-state i {
    margin-bottom: 12px;
    font-size: 32px;
  }
  
  .loading-state p {
    font-size: 13px;
  }
  
  
  /* Responsive */
  @media (max-width: 1100px) {
    .stats {
      grid-template-columns: repeat(2, minmax(0, 1fr));
    }
  
    .today-trek-list,
    .trek-grid {
      grid-template-columns: 1fr;
    }
  }
  
  @media (max-width: 650px) {
    .dashboard {
      padding: 18px;
    }
  
    .welcome-card {
      align-items: flex-start;
      flex-direction: column;
      padding: 22px;
    }
  
    .welcome-content h1 {
      font-size: 23px;
    }
  
    .date-box {
      text-align: left;
    }
  
    .stats {
      grid-template-columns: 1fr;
      gap: 12px;
    }
  
    .stat-card {
      padding: 17px;
    }
  
    .section-heading {
      align-items: flex-start;
    }
  
    .today-trek-card {
      padding: 15px;
    }
  
    .today-trek-meta {
      flex-direction: column;
      gap: 8px;
    }
  
    .trek-info {
      padding: 17px;
    }
  
    .schedule-card {
      padding: 7px 14px;
    }
  
    .schedule-item {
      flex-wrap: wrap;
    }
  
    .schedule-status {
      margin-left: 75px;
    }
  }
  </style>