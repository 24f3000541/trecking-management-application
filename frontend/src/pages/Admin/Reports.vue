<template>
    <div class="reports-page">
  
      <!-- Page Header -->
      <header class="page-header">
        <div>
          <p class="eyebrow">ADMIN ANALYTICS</p>
          <h1>Reports & Statistics</h1>
          <p class="subtitle">
            Analyse trekking activity, participant trends and booking performance.
          </p>
        </div>
  
        <div class="header-actions">
          <select
            v-model.number="selectedYear"
            class="year-filter"
            @change="loadReports"
            aria-label="Select reporting year"
          >
            <option
              v-for="year in availableYears"
              :key="year"
              :value="year"
            >
              {{ year }}
            </option>
          </select>
  
          <button
            type="button"
            class="primary-button"
            :disabled="loading"
            @click="loadReports"
          >
            <i class="bi bi-arrow-clockwise"></i>
            {{ loading ? 'Loading...' : 'Refresh Reports' }}
          </button>
        </div>
      </header>
  
  
      <!-- Error Message -->
      <div v-if="error" class="error-message" role="alert">
        <i class="bi bi-exclamation-circle-fill"></i>
        <span>{{ error }}</span>
  
        <button type="button" @click="loadReports">
          Retry
        </button>
      </div>
  
  
      <!-- Summary Cards -->
      <section class="stats-grid">
  
        <div class="stat-card">
          <div class="stat-icon treks-icon">
            <i class="bi bi-mountain"></i>
          </div>
  
          <div>
            <p>Treks Conducted</p>
            <h2>{{ formatNumber(summary.completed_treks) }}</h2>
            <small>Completed in {{ selectedYear }}</small>
          </div>
        </div>
  
  
        <div class="stat-card">
          <div class="stat-icon participants-icon">
            <i class="bi bi-people-fill"></i>
          </div>
  
          <div>
            <p>Registered Participants</p>
            <h2>{{ formatNumber(summary.total_participants) }}</h2>
            <small>On completed treks</small>
          </div>
        </div>
  
  
        <div class="stat-card">
          <div class="stat-icon users-icon">
            <i class="bi bi-person-check-fill"></i>
          </div>
  
          <div>
            <p>Unique Users</p>
            <h2>{{ formatNumber(summary.unique_users_participated) }}</h2>
            <small>On completed treks</small>
          </div>
        </div>
  
  
        <div class="stat-card">
          <div class="stat-icon bookings-icon">
            <i class="bi bi-ticket-perforated-fill"></i>
          </div>
  
          <div>
            <p>Total Bookings</p>
            <h2>{{ formatNumber(summary.total_bookings) }}</h2>
            <small>Created in {{ selectedYear }}</small>
          </div>
        </div>
  
      </section>
  
  
      <!-- Participation Information -->
      <div class="report-info">
        <i class="bi bi-info-circle"></i>
  
        <span>
          Participant statistics are calculated from non-cancelled
          bookings on completed treks. They represent registered
          participants, not independently verified attendance.
        </span>
      </div>
  
  
      <!-- Loading State -->
      <div v-if="loading" class="loading-state">
        <i class="bi bi-arrow-repeat loading-icon"></i>
        <p>Generating trekking reports...</p>
      </div>
  
  
      <template v-else-if="!error">
  
        <!-- Monthly Activity and Participant Trends -->
        <section class="chart-grid">
  
          <!-- Monthly Trek Activity -->
          <div class="chart-card">
  
            <div class="chart-header">
              <div>
                <h2>Monthly Trek Activity</h2>
                <p>Number of completed treks in each month.</p>
              </div>
  
              <button
                type="button"
                class="export-button"
                @click="downloadChart(monthlyChartInstance, 'monthly-trek-activity')"
              >
                <i class="bi bi-download"></i>
                PNG
              </button>
            </div>
  
            <div class="chart-container">
              <canvas ref="monthlyChartCanvas"></canvas>
            </div>
  
          </div>
  
  
          <!-- Participant Trends -->
          <div class="chart-card">
  
            <div class="chart-header">
              <div>
                <h2>Participant Trends</h2>
                <p>Registered participants on completed treks.</p>
              </div>
  
              <button
                type="button"
                class="export-button"
                @click="downloadChart(participantsChartInstance, 'participant-trends')"
              >
                <i class="bi bi-download"></i>
                PNG
              </button>
            </div>
  
            <div class="chart-container">
              <canvas ref="participantsChartCanvas"></canvas>
            </div>
  
          </div>
  
        </section>
  
  
        <!-- Booking Status and Popular Treks -->
        <section class="chart-grid">
  
          <!-- Booking Status -->
          <div class="chart-card">
  
            <div class="chart-header">
              <div>
                <h2>Booking Status Distribution</h2>
                <p>Bookings created in {{ selectedYear }}.</p>
              </div>
  
              <button
                type="button"
                class="export-button"
                @click="downloadChart(bookingChartInstance, 'booking-status')"
              >
                <i class="bi bi-download"></i>
                PNG
              </button>
            </div>
  
            <div class="chart-container">
              <canvas ref="bookingChartCanvas"></canvas>
            </div>
  
          </div>
  
  
          <!-- Popular Treks -->
          <div class="chart-card">
  
            <div class="chart-header">
              <div>
                <h2>Popular Treks</h2>
                <p>Top five completed treks by registered participants.</p>
              </div>
  
              <button
                type="button"
                class="export-button"
                @click="downloadChart(popularChartInstance, 'popular-treks')"
              >
                <i class="bi bi-download"></i>
                PNG
              </button>
            </div>
  
            <div class="chart-container">
              <canvas ref="popularChartCanvas"></canvas>
            </div>
  
          </div>
  
        </section>
  
  
        <!-- Current Trek Status -->
        <section class="chart-card status-chart-card">
  
          <div class="chart-header">
            <div>
              <h2>Current Trek Status</h2>
              <p>Current status distribution of all treks.</p>
            </div>
  
            <button
              type="button"
              class="export-button"
              @click="downloadChart(trekStatusChartInstance, 'trek-status')"
            >
              <i class="bi bi-download"></i>
              PNG
            </button>
          </div>
  
          <div class="status-chart-container">
            <canvas ref="trekStatusChartCanvas"></canvas>
          </div>
  
        </section>
  
  
        <!-- Popular Trek Details -->
        <section class="list-card">
  
          <div class="section-header">
            <div>
              <h2>Popular Trek Details</h2>
              <p>
                Rankings based on participants registered on completed treks.
              </p>
            </div>
  
            <span class="count-badge">
              Top {{ popularTreks.length }}
            </span>
          </div>
  
  
          <div v-if="!popularTreks.length" class="empty-state">
            <i class="bi bi-map"></i>
            <h3>No completed trek activity</h3>
            <p>
              No non-cancelled bookings were found for completed treks in
              {{ selectedYear }}.
            </p>
          </div>
  
  
          <div v-else class="table-wrapper">
  
            <table class="reports-table">
  
              <thead>
                <tr>
                  <th>Rank</th>
                  <th>Trek Name</th>
                  <th>Location</th>
                  <th>Bookings</th>
                  <th>Participants</th>
                </tr>
              </thead>
  
              <tbody>
                <tr
                  v-for="(trek, index) in popularTreks"
                  :key="trek.id"
                >
                  <td>
                    <span class="rank-badge">
                      #{{ index + 1 }}
                    </span>
                  </td>
  
                  <td>
                    <strong class="trek-name">
                      {{ trek.name }}
                    </strong>
                  </td>
  
                  <td>{{ trek.location }}</td>
  
                  <td>{{ formatNumber(trek.bookings) }}</td>
  
                  <td>
                    <strong>
                      {{ formatNumber(trek.participants) }}
                    </strong>
                  </td>
                </tr>
              </tbody>
  
            </table>
  
          </div>
  
        </section>
  
  
        <!-- CSV Export Placeholder -->
        <section class="export-card">
  
          <div class="export-card-content">
            <div class="export-icon">
              <i class="bi bi-filetype-csv"></i>
            </div>
  
            <div>
              <h2>Booking History CSV Export</h2>
              <p>
                Asynchronous trekking-history export will be connected
                after Redis and Celery integration.
              </p>
            </div>
          </div>
  
          <button
            type="button"
            class="secondary-button export-placeholder-button"
            @click="showCsvNotice = !showCsvNotice"
          >
            <i class="bi bi-download"></i>
            CSV Export
            <span class="coming-soon">Coming soon</span>
          </button>
  
          <div v-if="showCsvNotice" class="export-notice">
            <i class="bi bi-info-circle"></i>
            <span>
              This button is a placeholder. The asynchronous CSV export
              endpoint is not connected yet. The final user-triggered
              export will also be available from the User Dashboard,
              as specified in the project requirements.
            </span>
          </div>
  
        </section>
  
  
        <!-- Last Updated -->
        <p v-if="lastUpdated" class="last-updated">
          <i class="bi bi-clock-history"></i>
          Last updated: {{ lastUpdated }}
        </p>
  
      </template>
  
    </div>
  </template>
  
  
  <script setup>
  import { ref, onMounted, onBeforeUnmount, nextTick } from 'vue'
  import Chart from 'chart.js/auto'
  import api from '@/services/api'
  
  
  // ---------------------------------------------------
  // REPORTING YEAR
  // ---------------------------------------------------
  
  const currentYear = new Date().getFullYear()
  
  const availableYears = Array.from(
    { length: 6 },
    (_, index) => currentYear - index
  )
  
  const selectedYear = ref(currentYear)
  
  
  // ---------------------------------------------------
  // PAGE STATES
  // ---------------------------------------------------
  
  const loading = ref(true)
  const error = ref('')
  const lastUpdated = ref('')
  
  const showCsvNotice = ref(false)
  
  
  // ---------------------------------------------------
  // SUMMARY
  // ---------------------------------------------------
  
  const summary = ref({
    completed_treks: 0,
    total_participants: 0,
    unique_users_participated: 0,
    total_bookings: 0
  })
  
  
  // ---------------------------------------------------
  // REPORT DATA
  // ---------------------------------------------------
  
  const monthlyActivity = ref([])
  const bookingStatuses = ref([])
  const popularTreks = ref([])
  const trekStatuses = ref([])
  
  
  // ---------------------------------------------------
  // CHART CANVAS REFERENCES
  // ---------------------------------------------------
  
  const monthlyChartCanvas = ref(null)
  const participantsChartCanvas = ref(null)
  const bookingChartCanvas = ref(null)
  const popularChartCanvas = ref(null)
  const trekStatusChartCanvas = ref(null)
  
  
  // ---------------------------------------------------
  // CHART INSTANCES
  // ---------------------------------------------------
  
  let monthlyChartInstance = null
  let participantsChartInstance = null
  let bookingChartInstance = null
  let popularChartInstance = null
  let trekStatusChartInstance = null
  
  
  // ---------------------------------------------------
  // DESTROY EXISTING CHARTS
  // ---------------------------------------------------
  
  function destroyCharts() {
    const charts = [
      monthlyChartInstance,
      participantsChartInstance,
      bookingChartInstance,
      popularChartInstance,
      trekStatusChartInstance
    ]
  
    charts.forEach(chart => {
      if (chart) {
        chart.destroy()
      }
    })
  
    monthlyChartInstance = null
    participantsChartInstance = null
    bookingChartInstance = null
    popularChartInstance = null
    trekStatusChartInstance = null
  }
  
  
  // ---------------------------------------------------
  // LOAD REPORTS FROM BACKEND
  // ---------------------------------------------------
  
  async function loadReports() {
    loading.value = true
    error.value = ''
  
    // Destroy old charts before hiding their canvas elements.
    destroyCharts()
  
    let reportLoaded = false
  
    try {
      const response = await api.get('/admin/reports', {
        params: {
          year: selectedYear.value
        }
      })
  
      const data = response.data
  
      if (
        !data.summary ||
        !Array.isArray(data.monthly_activity) ||
        !Array.isArray(data.booking_status) ||
        !Array.isArray(data.popular_treks) ||
        !Array.isArray(data.trek_status)
      ) {
        throw new Error('The server returned invalid report data.')
      }
  
      summary.value = data.summary
  
      monthlyActivity.value = data.monthly_activity
      bookingStatuses.value = data.booking_status
      popularTreks.value = data.popular_treks
      trekStatuses.value = data.trek_status
  
      lastUpdated.value = new Date().toLocaleString('en-IN', {
        day: '2-digit',
        month: 'short',
        year: 'numeric',
        hour: '2-digit',
        minute: '2-digit'
      })
  
      reportLoaded = true
  
    } catch (err) {
      console.error('Error loading reports:', err)
  
      error.value =
        err.response?.data?.message ||
        err.message ||
        'Could not generate reports. Please try again.'
  
    } finally {
      loading.value = false
  
      // Wait for Vue to display the canvas elements.
      await nextTick()
  
      if (reportLoaded) {
        renderCharts()
      }
    }
  }
  
  
  // ---------------------------------------------------
  // MONTHLY TREK ACTIVITY CHART
  // ---------------------------------------------------
  
  function createMonthlyChart() {
    if (!monthlyChartCanvas.value) return
  
    const labels = monthlyActivity.value.map(
      item => item.month
    )
  
    const values = monthlyActivity.value.map(
      item => item.treks_conducted
    )
  
    monthlyChartInstance = new Chart(
      monthlyChartCanvas.value,
      {
        type: 'bar',
  
        data: {
          labels,
  
          datasets: [
            {
              label: 'Completed Treks',
              data: values,
              backgroundColor: '#22c55e',
              borderRadius: 7,
              maxBarThickness: 35
            }
          ]
        },
  
        options: {
          responsive: true,
          maintainAspectRatio: false,
  
          plugins: {
            legend: {
              display: false
            }
          },
  
          scales: {
            y: {
              beginAtZero: true,
              ticks: {
                precision: 0
              }
            }
          }
        }
      }
    )
  }
  
  
  // ---------------------------------------------------
  // PARTICIPANT TREND CHART
  // ---------------------------------------------------
  
  function createParticipantsChart() {
    if (!participantsChartCanvas.value) return
  
    const labels = monthlyActivity.value.map(
      item => item.month
    )
  
    const values = monthlyActivity.value.map(
      item => item.participants
    )
  
    participantsChartInstance = new Chart(
      participantsChartCanvas.value,
      {
        type: 'line',
  
        data: {
          labels,
  
          datasets: [
            {
              label: 'Registered Participants',
              data: values,
              borderColor: '#16a34a',
              backgroundColor: 'rgba(34, 197, 94, 0.12)',
              borderWidth: 3,
              fill: true,
              tension: 0.35,
              pointRadius: 4,
              pointHoverRadius: 6
            }
          ]
        },
  
        options: {
          responsive: true,
          maintainAspectRatio: false,
  
          plugins: {
            legend: {
              display: true,
              position: 'bottom'
            }
          },
  
          scales: {
            y: {
              beginAtZero: true,
              ticks: {
                precision: 0
              }
            }
          }
        }
      }
    )
  }
  
  
  // ---------------------------------------------------
  // BOOKING STATUS CHART
  // ---------------------------------------------------
  
  function createBookingChart() {
    if (!bookingChartCanvas.value) return
  
    const labels = bookingStatuses.value.map(
      item => item.status
    )
  
    const values = bookingStatuses.value.map(
      item => item.count
    )
  
    bookingChartInstance = new Chart(
      bookingChartCanvas.value,
      {
        type: 'doughnut',
  
        data: {
          labels,
  
          datasets: [
            {
              data: values,
              backgroundColor: [
                '#22c55e',
                '#ef4444',
                '#3b82f6',
                '#f59e0b',
                '#8b5cf6',
                '#64748b'
              ],
              borderWidth: 2,
              borderColor: '#ffffff'
            }
          ]
        },
  
        options: {
          responsive: true,
          maintainAspectRatio: false,
          cutout: '65%',
  
          plugins: {
            legend: {
              position: 'bottom'
            }
          }
        }
      }
    )
  }
  
  
  // ---------------------------------------------------
  // POPULAR TREKS CHART
  // ---------------------------------------------------
  
  function createPopularChart() {
    if (!popularChartCanvas.value) return
  
    const labels = popularTreks.value.map(
      item => item.name
    )
  
    const values = popularTreks.value.map(
      item => item.participants
    )
  
    popularChartInstance = new Chart(
      popularChartCanvas.value,
      {
        type: 'bar',
  
        data: {
          labels,
  
          datasets: [
            {
              label: 'Registered Participants',
              data: values,
              backgroundColor: '#22c55e',
              borderRadius: 6
            }
          ]
        },
  
        options: {
          indexAxis: 'y',
          responsive: true,
          maintainAspectRatio: false,
  
          plugins: {
            legend: {
              display: false
            }
          },
  
          scales: {
            x: {
              beginAtZero: true,
              ticks: {
                precision: 0
              }
            }
          }
        }
      }
    )
  }
  
  
  // ---------------------------------------------------
  // CURRENT TREK STATUS CHART
  // ---------------------------------------------------
  
  function createTrekStatusChart() {
    if (!trekStatusChartCanvas.value) return
  
    const labels = trekStatuses.value.map(
      item => item.status
    )
  
    const values = trekStatuses.value.map(
      item => item.count
    )
  
    trekStatusChartInstance = new Chart(
      trekStatusChartCanvas.value,
      {
        type: 'doughnut',
  
        data: {
          labels,
  
          datasets: [
            {
              data: values,
              backgroundColor: [
                '#22c55e',
                '#f59e0b',
                '#3b82f6',
                '#8b5cf6',
                '#ef4444',
                '#64748b'
              ],
              borderWidth: 2,
              borderColor: '#ffffff'
            }
          ]
        },
  
        options: {
          responsive: true,
          maintainAspectRatio: false,
          cutout: '65%',
  
          plugins: {
            legend: {
              position: 'bottom'
            }
          }
        }
      }
    )
  }
  
  
  // ---------------------------------------------------
  // RENDER ALL CHARTS
  // ---------------------------------------------------
  
  function renderCharts() {
    destroyCharts()
  
    createMonthlyChart()
    createParticipantsChart()
    createBookingChart()
    createPopularChart()
    createTrekStatusChart()
  }
  
  
  // ---------------------------------------------------
  // DOWNLOAD CHART AS PNG
  // ---------------------------------------------------
  
  function downloadChart(chart, filename) {
    if (!chart) return
  
    const imageUrl = chart.toBase64Image(
      'image/png',
      1
    )
  
    const link = document.createElement('a')
  
    link.href = imageUrl
    link.download = `${filename}-${selectedYear.value}.png`
  
    document.body.appendChild(link)
    link.click()
    document.body.removeChild(link)
  }
  
  
  // ---------------------------------------------------
  // FORMAT NUMBERS
  // ---------------------------------------------------
  
  function formatNumber(value) {
    return Number(value || 0).toLocaleString('en-IN')
  }
  
  
  // ---------------------------------------------------
  // LIFECYCLE
  // ---------------------------------------------------
  
  onMounted(() => {
    loadReports()
  })
  
  onBeforeUnmount(() => {
    destroyCharts()
  })
  </script>
  
  
  <style scoped>
  .reports-page {
    min-height: 100%;
    padding: 32px;
    background: #f8fafc;
  }
  
  
  /* Page Header */
  .page-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    flex-wrap: wrap;
    gap: 20px;
    margin-bottom: 28px;
  }
  
  .eyebrow {
    margin: 0 0 8px;
    color: #16a34a;
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 1.4px;
  }
  
  .page-header h1 {
    margin: 0;
    color: #111827;
    font-size: 30px;
    font-weight: 750;
  }
  
  .subtitle {
    margin: 9px 0 0;
    color: #6b7280;
    font-size: 14px;
  }
  
  .header-actions {
    display: flex;
    align-items: center;
    flex-wrap: wrap;
    gap: 11px;
  }
  
  .year-filter {
    min-height: 44px;
    padding: 9px 13px;
    border: 1px solid #d1d5db;
    border-radius: 9px;
    background: #fff;
    color: #374151;
    font: inherit;
    font-size: 13px;
  }
  
  
  /* Buttons */
  .primary-button,
  .secondary-button {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    gap: 9px;
    padding: 11px 16px;
    border-radius: 9px;
    font: inherit;
    font-size: 13px;
    font-weight: 600;
    cursor: pointer;
    transition: 0.2s ease;
  }
  
  .primary-button {
    border: 1px solid #22c55e;
    background: #22c55e;
    color: #fff;
  }
  
  .primary-button:hover:not(:disabled) {
    background: #16a34a;
    border-color: #16a34a;
  }
  
  .secondary-button {
    border: 1px solid #d1d5db;
    background: #fff;
    color: #374151;
  }
  
  .secondary-button:hover {
    background: #f3f4f6;
  }
  
  button:disabled {
    opacity: 0.6;
    cursor: not-allowed;
  }
  
  
  /* Error */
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
    font-size: 14px;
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
  
  
  /* Statistics */
  .stats-grid {
    display: grid;
    grid-template-columns: repeat(4, minmax(0, 1fr));
    gap: 18px;
    margin-bottom: 20px;
  }
  
  .stat-card {
    display: flex;
    align-items: center;
    gap: 15px;
    min-width: 0;
    padding: 21px;
    border: 1px solid #e5e7eb;
    border-radius: 13px;
    background: #fff;
    box-shadow: 0 5px 18px rgba(15, 23, 42, 0.04);
  }
  
  .stat-icon {
    display: flex;
    align-items: center;
    justify-content: center;
    flex-shrink: 0;
    width: 48px;
    height: 48px;
    border-radius: 11px;
    font-size: 21px;
  }
  
  .treks-icon {
    background: #dcfce7;
    color: #15803d;
  }
  
  .participants-icon {
    background: #eff6ff;
    color: #2563eb;
  }
  
  .users-icon {
    background: #f3e8ff;
    color: #9333ea;
  }
  
  .bookings-icon {
    background: #fef3c7;
    color: #b45309;
  }
  
  .stat-card p {
    margin: 0 0 5px;
    color: #6b7280;
    font-size: 13px;
    font-weight: 500;
  }
  
  .stat-card h2 {
    margin: 0;
    color: #111827;
    font-size: 25px;
    font-weight: 750;
  }
  
  .stat-card small {
    display: block;
    margin-top: 5px;
    color: #9ca3af;
    font-size: 11px;
  }
  
  
  /* Report Information */
  .report-info {
    display: flex;
    align-items: flex-start;
    gap: 10px;
    margin-bottom: 25px;
    padding: 13px 15px;
    border: 1px solid #dbeafe;
    border-radius: 9px;
    background: #eff6ff;
    color: #1e40af;
    font-size: 12px;
    line-height: 1.5;
  }
  
  .report-info i {
    flex-shrink: 0;
    font-size: 16px;
  }
  
  
  /* Chart Layout */
  .chart-grid {
    display: grid;
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: 20px;
    margin-bottom: 20px;
  }
  
  .chart-card {
    min-width: 0;
    margin-bottom: 20px;
    padding: 23px;
    border: 1px solid #e5e7eb;
    border-radius: 15px;
    background: #fff;
    box-shadow: 0 5px 18px rgba(15, 23, 42, 0.04);
  }
  
  .chart-grid .chart-card {
    margin-bottom: 0;
  }
  
  .chart-header {
    display: flex;
    justify-content: space-between;
    align-items: flex-start;
    gap: 13px;
    margin-bottom: 20px;
  }
  
  .chart-header h2 {
    margin: 0;
    color: #111827;
    font-size: 17px;
    font-weight: 700;
  }
  
  .chart-header p {
    margin: 7px 0 0;
    color: #6b7280;
    font-size: 12px;
    line-height: 1.5;
  }
  
  .chart-container {
    position: relative;
    width: 100%;
    height: 290px;
  }
  
  .status-chart-card {
    margin-bottom: 25px;
  }
  
  .status-chart-container {
    position: relative;
    width: 100%;
    max-width: 520px;
    height: 320px;
    margin: 0 auto;
  }
  
  
  /* Chart Export Button */
  .export-button {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    flex-shrink: 0;
    gap: 6px;
    padding: 8px 10px;
    border: 1px solid #d1d5db;
    border-radius: 7px;
    background: #fff;
    color: #374151;
    font-size: 11px;
    font-weight: 650;
    cursor: pointer;
    transition: 0.2s ease;
  }
  
  .export-button:hover {
    border-color: #22c55e;
    background: #f0fdf4;
    color: #15803d;
  }
  
  
  /* Popular Trek Table */
  .list-card {
    margin-bottom: 22px;
    padding: 25px;
    border: 1px solid #e5e7eb;
    border-radius: 15px;
    background: #fff;
    box-shadow: 0 5px 18px rgba(15, 23, 42, 0.04);
  }
  
  .section-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 15px;
    margin-bottom: 20px;
  }
  
  .section-header h2 {
    margin: 0;
    color: #111827;
    font-size: 19px;
    font-weight: 700;
  }
  
  .section-header p {
    margin: 7px 0 0;
    color: #6b7280;
    font-size: 13px;
  }
  
  .count-badge {
    padding: 7px 11px;
    border-radius: 20px;
    background: #f0fdf4;
    color: #15803d;
    font-size: 12px;
    font-weight: 700;
  }
  
  .table-wrapper {
    width: 100%;
    overflow-x: auto;
  }
  
  .reports-table {
    width: 100%;
    min-width: 600px;
    border-collapse: collapse;
    text-align: left;
  }
  
  .reports-table thead {
    background: #f9fafb;
  }
  
  .reports-table th {
    padding: 14px 13px;
    border-bottom: 1px solid #e5e7eb;
    color: #6b7280;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 0.5px;
    text-transform: uppercase;
  }
  
  .reports-table td {
    padding: 15px 13px;
    border-bottom: 1px solid #f1f5f9;
    color: #374151;
    font-size: 13px;
  }
  
  .reports-table tbody tr:hover {
    background: #fafafa;
  }
  
  .rank-badge {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    min-width: 35px;
    padding: 6px;
    border-radius: 7px;
    background: #f0fdf4;
    color: #15803d;
    font-size: 12px;
    font-weight: 750;
  }
  
  .trek-name {
    color: #111827;
    font-weight: 650;
  }
  
  
  /* CSV Export Placeholder */
  .export-card {
    display: flex;
    justify-content: space-between;
    align-items: center;
    flex-wrap: wrap;
    gap: 18px;
    margin-bottom: 20px;
    padding: 22px;
    border: 1px solid #e5e7eb;
    border-radius: 13px;
    background: #fff;
    box-shadow: 0 5px 18px rgba(15, 23, 42, 0.04);
  }
  
  .export-card-content {
    display: flex;
    align-items: center;
    gap: 14px;
  }
  
  .export-icon {
    display: flex;
    align-items: center;
    justify-content: center;
    width: 46px;
    height: 46px;
    flex-shrink: 0;
    border-radius: 10px;
    background: #eff6ff;
    color: #2563eb;
    font-size: 22px;
  }
  
  .export-card h2 {
    margin: 0;
    color: #111827;
    font-size: 15px;
    font-weight: 700;
  }
  
  .export-card p {
    max-width: 540px;
    margin: 6px 0 0;
    color: #6b7280;
    font-size: 12px;
    line-height: 1.5;
  }
  
  .export-placeholder-button {
    white-space: nowrap;
  }
  
  .coming-soon {
    padding: 3px 6px;
    border-radius: 5px;
    background: #f3f4f6;
    color: #6b7280;
    font-size: 10px;
  }
  
  .export-notice {
    display: flex;
    align-items: flex-start;
    flex-basis: 100%;
    gap: 9px;
    padding: 12px;
    border: 1px solid #dbeafe;
    border-radius: 8px;
    background: #eff6ff;
    color: #1e40af;
    font-size: 12px;
    line-height: 1.5;
  }
  
  .export-notice i {
    flex-shrink: 0;
    margin-top: 1px;
  }
  
  
  /* Loading and Empty States */
  .loading-state,
  .empty-state {
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    min-height: 230px;
    padding: 30px;
    color: #9ca3af;
    text-align: center;
  }
  
  .loading-state > i,
  .empty-state > i {
    margin-bottom: 12px;
    font-size: 35px;
  }
  
  .empty-state h3 {
    margin: 0;
    color: #374151;
    font-size: 16px;
  }
  
  .loading-state p,
  .empty-state p {
    margin: 7px 0 0;
    font-size: 13px;
  }
  
  .loading-icon {
    animation: spin 1s linear infinite;
  }
  
  @keyframes spin {
    to {
      transform: rotate(360deg);
    }
  }
  
  
  /* Last Updated */
  .last-updated {
    display: flex;
    align-items: center;
    justify-content: flex-end;
    gap: 7px;
    margin: 16px 0 0;
    color: #9ca3af;
    font-size: 11px;
  }
  
  
  /* Responsive */
  @media (max-width: 1100px) {
    .stats-grid {
      grid-template-columns: repeat(2, minmax(0, 1fr));
    }
  
    .chart-grid {
      grid-template-columns: 1fr;
    }
  }
  
  @media (max-width: 650px) {
    .reports-page {
      padding: 18px;
    }
  
    .page-header h1 {
      font-size: 25px;
    }
  
    .header-actions {
      width: 100%;
    }
  
    .year-filter {
      flex: 1;
    }
  
    .stats-grid {
      grid-template-columns: 1fr;
    }
  
    .chart-card,
    .list-card {
      padding: 17px;
    }
  
    .chart-container {
      height: 250px;
    }
  
    .status-chart-container {
      height: 260px;
    }
  
    .chart-header h2 {
      font-size: 15px;
    }
  
    .export-card {
      align-items: flex-start;
      flex-direction: column;
      padding: 17px;
    }
  
    .export-placeholder-button {
      width: 100%;
    }
  }
  </style>