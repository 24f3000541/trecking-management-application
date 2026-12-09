<template>
    <div class="participants-page">
  
      <!-- Page Header -->
      <header class="page-header">
        <div>
          <p class="eyebrow">STAFF WORKSPACE</p>
          <h1>Participant Management</h1>
          <p class="subtitle">
            View registered users and manage registrations for your assigned treks.
          </p>
        </div>
  
        <button
          type="button"
          class="refresh-button"
          :disabled="loadingPage || loadingParticipants"
          @click="loadPage"
        >
          <i class="bi bi-arrow-clockwise"></i>
          Refresh
        </button>
      </header>
  
  
      <!-- Page Error -->
      <div v-if="error" class="error-message" role="alert">
        <i class="bi bi-exclamation-circle-fill"></i>
        <span>{{ error }}</span>
  
        <button type="button" @click="loadPage">
          Retry
        </button>
      </div>
  
  
      <!-- Success Message -->
      <div v-if="success" class="success-message" role="status">
        <i class="bi bi-check-circle-fill"></i>
        {{ success }}
      </div>
  
  
      <!-- Initial Loading -->
      <div v-if="loadingPage" class="loading-state">
        <i class="bi bi-arrow-repeat loading-icon"></i>
        <p>Loading assigned treks...</p>
      </div>
  
  
      <template v-else>
  
        <!-- No Assigned Treks -->
        <div v-if="!treks.length" class="empty-card">
          <i class="bi bi-people"></i>
          <h3>No assigned treks</h3>
          <p>
            Participant registrations will appear here after Admin
            assigns treks to your account.
          </p>
        </div>
  
  
        <template v-else>
  
          <!-- Trek Selector -->
          <section class="trek-selector-card">
  
            <div class="selector-heading">
              <div>
                <h2>Select Trek</h2>
                <p>
                  Choose one of your assigned treks to view its participants.
                </p>
              </div>
  
              <span class="assigned-count">
                {{ treks.length }} assigned
              </span>
            </div>
  
  
            <div class="selector-control">
  
              <i class="bi bi-map-fill"></i>
  
              <select
                v-model.number="selectedTrekId"
                @change="changeTrek"
                aria-label="Select assigned trek"
              >
                <option
                  v-for="trek in treks"
                  :key="trek.id"
                  :value="trek.id"
                >
                  {{ trek.name }} — {{ trek.location }}
                </option>
              </select>
  
            </div>
  
  
            <!-- Selected Trek Information -->
            <div v-if="selectedTrek" class="selected-trek-info">
  
              <div class="selected-trek-main">
                <div>
                  <span class="trek-label">
                    SELECTED TREK
                  </span>
  
                  <h3>{{ selectedTrek.name }}</h3>
  
                  <p>
                    <i class="bi bi-geo-alt"></i>
                    {{ selectedTrek.location }}
                  </p>
                </div>
  
                <span
                  class="status-badge"
                  :class="statusClass(selectedTrek.status)"
                >
                  {{ selectedTrek.status }}
                </span>
              </div>
  
  
              <div class="selected-trek-meta">
  
                <span>
                  <i class="bi bi-calendar3"></i>
                  {{ formatDateRange(selectedTrek.start_date, selectedTrek.end_date) }}
                </span>
  
                <span>
                  <i class="bi bi-grid-3x3-gap"></i>
                  {{ selectedTrek.available_slots }} /
                  {{ selectedTrek.total_slots }} slots available
                </span>
  
              </div>
  
            </div>
  
          </section>
  
  
          <!-- Participant Statistics -->
          <section class="stats-grid">
  
            <div class="stat-card">
              <div class="stat-icon users-icon">
                <i class="bi bi-people-fill"></i>
              </div>
  
              <div>
                <h2>{{ summary.registered_users }}</h2>
                <p>Registered Users</p>
              </div>
            </div>
  
  
            <div class="stat-card">
              <div class="stat-icon participants-icon">
                <i class="bi bi-person-check-fill"></i>
              </div>
  
              <div>
                <h2>{{ summary.total_participants }}</h2>
                <p>Total Participants</p>
              </div>
            </div>
  
  
            <div class="stat-card">
              <div class="stat-icon active-icon">
                <i class="bi bi-ticket-perforated-fill"></i>
              </div>
  
              <div>
                <h2>{{ summary.active_bookings }}</h2>
                <p>Active Bookings</p>
              </div>
            </div>
  
  
            <div class="stat-card">
              <div class="stat-icon cancelled-icon">
                <i class="bi bi-x-circle-fill"></i>
              </div>
  
              <div>
                <h2>{{ summary.cancelled_bookings }}</h2>
                <p>Cancelled Bookings</p>
              </div>
            </div>
  
          </section>
  
  
          <!-- Participant Records -->
          <section class="list-card">
  
            <div class="section-header">
              <div>
                <h2>Registered Participants</h2>
                <p>
                  View registration and contact information for this trek.
                </p>
              </div>
  
              <span class="count-badge">
                {{ pagination.total }} records
              </span>
            </div>
  
  
            <!-- Search and Filters -->
            <div class="filter-bar">
  
              <div class="search-box">
                <i class="bi bi-search"></i>
  
                <input
                  v-model.trim="searchInput"
                  type="text"
                  placeholder="Search booking ID, username, email or phone..."
                  @keyup.enter="applyFilters"
                />
              </div>
  
  
              <select
                v-model="statusFilter"
                class="status-filter"
                @change="applyFilters"
              >
                <option value="">All Registrations</option>
                <option value="ACTIVE">Active</option>
                <option value="CANCELLED">Cancelled</option>
              </select>
  
  
              <button
                type="button"
                class="search-button"
                @click="applyFilters"
              >
                Search
              </button>
  
  
              <button
                v-if="searchInput || appliedSearch || statusFilter"
                type="button"
                class="clear-button"
                @click="clearFilters"
              >
                Clear
              </button>
  
            </div>
  
  
            <!-- Participant API Error -->
            <div
              v-if="participantsError"
              class="error-message table-error"
              role="alert"
            >
              <i class="bi bi-exclamation-circle"></i>
              <span>{{ participantsError }}</span>
              <button type="button" @click="loadParticipants">
                Retry
              </button>
            </div>
  
  
            <!-- Loading Participants -->
            <div
              v-else-if="loadingParticipants"
              class="empty-state"
            >
              <i class="bi bi-arrow-repeat loading-icon"></i>
              <p>Loading participant records...</p>
            </div>
  
  
            <!-- No Records -->
            <div
              v-else-if="!participants.length"
              class="empty-state"
            >
              <i class="bi bi-people"></i>
              <h3>No participants found</h3>
              <p>
                There are no registrations matching your search or filter.
              </p>
            </div>
  
  
            <!-- Participant Table -->
            <div
              v-else
              class="table-wrapper"
            >
  
              <table class="participants-table">
  
                <thead>
                  <tr>
                    <th>Booking</th>
                    <th>Participant</th>
                    <th>Contact</th>
                    <th>Booking Date</th>
                    <th>Persons</th>
                    <th>Payment</th>
                    <th>Registration Status</th>
                    <th>Action</th>
                  </tr>
                </thead>
  
  
                <tbody>
  
                  <tr
                    v-for="participant in participants"
                    :key="participant.booking_id"
                  >
  
                    <!-- Booking ID -->
                    <td>
                      <strong class="booking-id">
                        #{{ participant.booking_id }}
                      </strong>
  
                      <small class="booking-user-id">
                        User ID: {{ participant.user_id }}
                      </small>
                    </td>
  
  
                    <!-- Username -->
                    <td>
                      <div class="user-cell">
  
                        <div class="user-avatar">
                          {{
                            participant.username
                              ?.charAt(0)
                              ?.toUpperCase() || 'U'
                          }}
                        </div>
  
                        <div>
                          <strong class="username">
                            {{ participant.username }}
                          </strong>
  
                          <small
                            v-if="participant.user_active === false"
                            class="inactive-user"
                          >
                            Account deactivated
                          </small>
                        </div>
  
                      </div>
                    </td>
  
  
                    <!-- Contact -->
                    <td>
                      <span class="email-text">
                        {{ participant.email || '—' }}
                      </span>
  
                      <small class="phone-text">
                        {{ participant.phone || 'Phone not provided' }}
                      </small>
                    </td>
  
  
                    <!-- Booking Date -->
                    <td>
                      {{ formatDateTime(participant.booking_date) }}
                    </td>
  
  
                    <!-- Participant Count -->
                    <td>
                      <span class="person-count">
                        <i class="bi bi-people"></i>
                        {{ participant.participants }}
                      </span>
                    </td>
  
  
                    <!-- Payment Status -->
                    <td>
                      <span
                        class="payment-badge"
                        :class="paymentClass(participant.payment_status)"
                      >
                        {{ participant.payment_status || 'UNKNOWN' }}
                      </span>
                    </td>
  
  
                    <!-- Booking Status -->
                    <td>
                      <span
                        class="status-badge"
                        :class="statusClass(participant.status)"
                      >
                        {{ participant.status }}
                      </span>
                    </td>
  
  
                    <!-- Actions -->
                    <td>
  
                      <button
                        v-if="participant.can_cancel"
                        type="button"
                        class="cancel-registration-button"
                        :disabled="cancellingBookingId === participant.booking_id"
                        @click="cancelRegistration(participant)"
                      >
                        <i class="bi bi-x-circle"></i>
  
                        {{
                          cancellingBookingId === participant.booking_id
                            ? 'Cancelling...'
                            : 'Cancel'
                        }}
                      </button>
  
  
                      <span
                        v-else-if="participant.status === 'CANCELLED'"
                        class="history-label"
                      >
                        <i class="bi bi-clock-history"></i>
                        History retained
                      </span>
  
  
                      <span
                        v-else
                        class="locked-label"
                      >
                        <i class="bi bi-lock-fill"></i>
                        Locked
                      </span>
  
                    </td>
  
                  </tr>
  
                </tbody>
  
              </table>
  
            </div>
  
  
            <!-- Pagination -->
            <div
              v-if="!loadingParticipants && pagination.total > 0"
              class="pagination-section"
            >
  
              <p>
                Showing
                {{ (pagination.page - 1) * pagination.per_page + 1 }}
                to
                {{ Math.min(
                  pagination.page * pagination.per_page,
                  pagination.total
                ) }}
                of {{ pagination.total }} registrations
              </p>
  
  
              <div class="pagination-controls">
  
                <button
                  type="button"
                  class="page-button"
                  :disabled="pagination.page <= 1"
                  @click="changePage(pagination.page - 1)"
                >
                  <i class="bi bi-chevron-left"></i>
                  Previous
                </button>
  
                <span class="page-number">
                  {{ pagination.page }} / {{ pagination.pages }}
                </span>
  
                <button
                  type="button"
                  class="page-button"
                  :disabled="pagination.page >= pagination.pages"
                  @click="changePage(pagination.page + 1)"
                >
                  Next
                  <i class="bi bi-chevron-right"></i>
                </button>
  
              </div>
  
            </div>
  
          </section>
  
  
          <!-- Information Note -->
          <div class="history-note">
            <i class="bi bi-shield-check"></i>
  
            <span>
              Cancelled registrations are retained as historical records.
              Cancellation is available only before a trek starts.
            </span>
          </div>
  
        </template>
  
      </template>
  
    </div>
  </template>
  
  
  <script setup>
  import { ref, computed, onMounted } from 'vue'
  import api from '@/services/api'
  
  
  // ---------------------------------------------------
  // PAGE STATES
  // ---------------------------------------------------
  
  const loadingPage = ref(true)
  const loadingParticipants = ref(false)
  
  const error = ref('')
  const participantsError = ref('')
  const success = ref('')
  
  
  // ---------------------------------------------------
  // ASSIGNED TREKS
  // ---------------------------------------------------
  
  const treks = ref([])
  const selectedTrekId = ref(null)
  
  const selectedTrek = computed(() => {
    return treks.value.find(
      trek => trek.id === selectedTrekId.value
    ) || null
  })
  
  
  // ---------------------------------------------------
  // PARTICIPANT DATA
  // ---------------------------------------------------
  
  const participants = ref([])
  
  
  // ---------------------------------------------------
  // PARTICIPANT SUMMARY
  // ---------------------------------------------------
  
  const summary = ref({
    total_bookings: 0,
    active_bookings: 0,
    cancelled_bookings: 0,
    registered_users: 0,
    total_participants: 0
  })
  
  
  // ---------------------------------------------------
  // SEARCH AND FILTERS
  // ---------------------------------------------------
  
  const searchInput = ref('')
  const appliedSearch = ref('')
  const statusFilter = ref('')
  
  
  // ---------------------------------------------------
  // PAGINATION
  // ---------------------------------------------------
  
  const pagination = ref({
    page: 1,
    per_page: 10,
    total: 0,
    pages: 1
  })
  
  
  // ---------------------------------------------------
  // CANCELLATION STATE
  // ---------------------------------------------------
  
  const cancellingBookingId = ref(null)
  
  
  // ---------------------------------------------------
  // LOAD ASSIGNED TREKS
  // ---------------------------------------------------
  
  async function loadAssignedTreks() {
  
    const previousTrekId = selectedTrekId.value
  
    const response = await api.get('/staff/dashboard')
  
    if (!Array.isArray(response.data.treks)) {
      throw new Error('Invalid assigned trek response.')
    }
  
    treks.value = response.data.treks.map(trek => ({
      ...trek,
      status: String(trek.status || '').toUpperCase()
    }))
  
    // Keep the currently selected trek when refreshing.
    const previousTrekExists = treks.value.some(
      trek => trek.id === previousTrekId
    )
  
    if (previousTrekExists) {
      selectedTrekId.value = previousTrekId
    } else {
      selectedTrekId.value = treks.value.length
        ? treks.value[0].id
        : null
    }
  
  }
  
  
  // ---------------------------------------------------
  // LOAD PARTICIPANTS
  // ---------------------------------------------------
  
  async function loadParticipants() {
  
    if (!selectedTrekId.value) {
      participants.value = []
      return
    }
  
    loadingParticipants.value = true
    participantsError.value = ''
  
    try {
  
      const response = await api.get(
        `/staff/treks/${selectedTrekId.value}/participants`,
        {
          params: {
            page: pagination.value.page,
            per_page: pagination.value.per_page,
            search: appliedSearch.value || undefined,
            status: statusFilter.value || undefined
          }
        }
      )
  
      const data = response.data
  
      if (!Array.isArray(data.participants)) {
        throw new Error('Invalid participant response.')
      }
  
      participants.value = data.participants
  
      summary.value = data.summary || {
        total_bookings: 0,
        active_bookings: 0,
        cancelled_bookings: 0,
        registered_users: 0,
        total_participants: 0
      }
  
      pagination.value = {
        page: data.pagination?.page || 1,
        per_page: data.pagination?.per_page || 10,
        total: data.pagination?.total || 0,
        pages: Math.max(data.pagination?.pages || 1, 1)
      }
  
    } catch (err) {
  
      console.error('Error loading participants:', err)
  
      participantsError.value =
        err.response?.data?.message ||
        err.message ||
        'Could not load participant records.'
  
      participants.value = []
  
    } finally {
  
      loadingParticipants.value = false
  
    }
  
  }
  
  
  // ---------------------------------------------------
  // LOAD COMPLETE PAGE
  // ---------------------------------------------------
  
  async function loadPage() {
  
    loadingPage.value = true
    error.value = ''
    success.value = ''
  
    try {
  
      await loadAssignedTreks()
  
      pagination.value.page = 1
  
      await loadParticipants()
  
    } catch (err) {
  
      console.error('Error loading participant page:', err)
  
      error.value =
        err.response?.data?.message ||
        err.message ||
        'Could not load assigned treks.'
  
    } finally {
  
      loadingPage.value = false
  
    }
  
  }
  
  
  // ---------------------------------------------------
  // CHANGE SELECTED TREK
  // ---------------------------------------------------
  
  async function changeTrek() {
  
    pagination.value.page = 1
  
    searchInput.value = ''
    appliedSearch.value = ''
    statusFilter.value = ''
  
    summary.value = {
      total_bookings: 0,
      active_bookings: 0,
      cancelled_bookings: 0,
      registered_users: 0,
      total_participants: 0
    }
  
    participants.value = []
  
    success.value = ''
  
    await loadParticipants()
  
  }
  
  
  // ---------------------------------------------------
  // APPLY SEARCH AND FILTERS
  // ---------------------------------------------------
  
  function applyFilters() {
  
    appliedSearch.value = searchInput.value.trim()
  
    pagination.value.page = 1
  
    loadParticipants()
  
  }
  
  
  // ---------------------------------------------------
  // CLEAR FILTERS
  // ---------------------------------------------------
  
  function clearFilters() {
  
    searchInput.value = ''
    appliedSearch.value = ''
    statusFilter.value = ''
  
    pagination.value.page = 1
  
    loadParticipants()
  
  }
  
  
  // ---------------------------------------------------
  // CHANGE PAGE
  // ---------------------------------------------------
  
  function changePage(newPage) {
  
    if (
      newPage < 1 ||
      newPage > pagination.value.pages ||
      newPage === pagination.value.page
    ) {
      return
    }
  
    pagination.value.page = newPage
  
    loadParticipants()
  
  }
  
  
  // ---------------------------------------------------
  // CANCEL REGISTRATION
  // ---------------------------------------------------
  
  async function cancelRegistration(participant) {
  
    if (!participant.can_cancel) return
  
    const confirmed = window.confirm(
      `Are you sure you want to cancel the registration for ${participant.username}? ` +
      `This booking will remain in the trekking history.`
    )
  
    if (!confirmed) return
  
    cancellingBookingId.value = participant.booking_id
  
    success.value = ''
    participantsError.value = ''
  
    try {
  
      const response = await api.put(
        `/staff/bookings/${participant.booking_id}/cancel`
      )
  
      success.value =
        response.data.message ||
        'Registration cancelled successfully.'
  
      // Refresh trek slots and participant records.
      await loadAssignedTreks()
  
      await loadParticipants()
  
    } catch (err) {
  
      console.error('Error cancelling registration:', err)
  
      participantsError.value =
        err.response?.data?.message ||
        'Could not cancel registration. Please try again.'
  
    } finally {
  
      cancellingBookingId.value = null
  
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
  
    const monthName = new Date(
      Number(year),
      Number(month) - 1,
      Number(day)
    ).toLocaleString('en-IN', {
      month: 'short'
    })
  
    return `${day} ${monthName} ${year}`
  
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
  // FORMAT DATE AND TIME
  // ---------------------------------------------------
  
  function formatDateTime(value) {
  
    if (!value) return '—'
  
    const date = new Date(value)
  
    if (Number.isNaN(date.getTime())) {
      return value
    }
  
    return date.toLocaleString('en-IN', {
      day: '2-digit',
      month: 'short',
      year: 'numeric',
      hour: '2-digit',
      minute: '2-digit'
    })
  
  }
  
  
  // ---------------------------------------------------
  // STATUS CLASS
  // ---------------------------------------------------
  
  function statusClass(value) {
  
    return String(value || 'unknown')
      .toLowerCase()
      .replaceAll(' ', '-')
  
  }
  
  
  // ---------------------------------------------------
  // PAYMENT CLASS
  // ---------------------------------------------------
  
  function paymentClass(value) {
  
    return String(value || 'unknown')
      .toLowerCase()
      .replaceAll(' ', '-')
  
  }
  
  
  // ---------------------------------------------------
  // INITIAL LOAD
  // ---------------------------------------------------
  
  onMounted(() => {
    loadPage()
  })
  </script>
  
  
  <style scoped>
  .participants-page {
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
    gap: 18px;
    margin-bottom: 27px;
  }
  
  .eyebrow {
    margin: 0 0 8px;
    color: #16a34a;
    font-size: 11px;
    font-weight: 750;
    letter-spacing: 1.4px;
  }
  
  .page-header h1 {
    margin: 0;
    color: #111827;
    font-size: 29px;
    font-weight: 750;
  }
  
  .subtitle {
    margin: 8px 0 0;
    color: #6b7280;
    font-size: 13px;
  }
  
  
  /* Buttons */
  .refresh-button,
  .search-button,
  .clear-button,
  .page-button {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    gap: 8px;
    padding: 10px 14px;
    border-radius: 8px;
    font: inherit;
    font-size: 12px;
    font-weight: 650;
    cursor: pointer;
    transition: 0.2s ease;
  }
  
  .refresh-button,
  .clear-button,
  .page-button {
    border: 1px solid #d1d5db;
    background: #fff;
    color: #374151;
  }
  
  .refresh-button:hover:not(:disabled),
  .clear-button:hover,
  .page-button:hover:not(:disabled) {
    border-color: #22c55e;
    background: #f0fdf4;
    color: #15803d;
  }
  
  .search-button {
    border: 1px solid #22c55e;
    background: #22c55e;
    color: #fff;
  }
  
  .search-button:hover {
    border-color: #16a34a;
    background: #16a34a;
  }
  
  button:disabled {
    opacity: 0.6;
    cursor: not-allowed;
  }
  
  
  /* Messages */
  .error-message,
  .success-message {
    display: flex;
    align-items: center;
    gap: 10px;
    margin-bottom: 20px;
    padding: 13px 16px;
    border-radius: 9px;
    font-size: 13px;
  }
  
  .error-message {
    border: 1px solid #fecaca;
    background: #fef2f2;
    color: #b91c1c;
  }
  
  .success-message {
    border: 1px solid #bbf7d0;
    background: #f0fdf4;
    color: #15803d;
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
  
  .table-error {
    margin-bottom: 15px;
  }
  
  
  /* Trek Selector */
  .trek-selector-card {
    margin-bottom: 22px;
    padding: 22px;
    border: 1px solid #e5e7eb;
    border-radius: 14px;
    background: #fff;
    box-shadow: 0 5px 18px rgba(15, 23, 42, 0.04);
  }
  
  .selector-heading {
    display: flex;
    justify-content: space-between;
    align-items: center;
    flex-wrap: wrap;
    gap: 13px;
    margin-bottom: 16px;
  }
  
  .selector-heading h2 {
    margin: 0;
    color: #111827;
    font-size: 17px;
    font-weight: 750;
  }
  
  .selector-heading p {
    margin: 6px 0 0;
    color: #6b7280;
    font-size: 12px;
  }
  
  .assigned-count,
  .count-badge {
    padding: 7px 11px;
    border-radius: 20px;
    background: #f0fdf4;
    color: #15803d;
    font-size: 11px;
    font-weight: 750;
  }
  
  .selector-control {
    display: flex;
    align-items: center;
    gap: 11px;
    padding: 0 13px;
    border: 1px solid #d1d5db;
    border-radius: 9px;
    background: #fff;
    color: #16a34a;
  }
  
  .selector-control:focus-within {
    border-color: #22c55e;
    box-shadow: 0 0 0 3px rgba(34, 197, 94, 0.1);
  }
  
  .selector-control select {
    flex: 1;
    min-width: 0;
    min-height: 46px;
    border: none;
    outline: none;
    background: transparent;
    color: #111827;
    font: inherit;
    font-size: 13px;
  }
  
  
  /* Selected Trek Details */
  .selected-trek-info {
    margin-top: 18px;
    padding: 16px;
    border: 1px solid #e5e7eb;
    border-radius: 10px;
    background: #f9fafb;
  }
  
  .selected-trek-main {
    display: flex;
    justify-content: space-between;
    align-items: flex-start;
    flex-wrap: wrap;
    gap: 12px;
  }
  
  .trek-label {
    color: #16a34a;
    font-size: 10px;
    font-weight: 750;
    letter-spacing: 1px;
  }
  
  .selected-trek-main h3 {
    margin: 6px 0;
    color: #111827;
    font-size: 17px;
    font-weight: 750;
  }
  
  .selected-trek-main p {
    margin: 0;
    color: #6b7280;
    font-size: 12px;
  }
  
  .selected-trek-meta {
    display: flex;
    flex-wrap: wrap;
    gap: 18px;
    margin-top: 15px;
    padding-top: 13px;
    border-top: 1px solid #e5e7eb;
  }
  
  .selected-trek-meta span {
    display: inline-flex;
    align-items: center;
    gap: 7px;
    color: #6b7280;
    font-size: 11px;
  }
  
  
  /* Status Badges */
  .status-badge,
  .payment-badge {
    display: inline-flex;
    align-items: center;
    padding: 6px 9px;
    border-radius: 20px;
    font-size: 10px;
    font-weight: 750;
    white-space: nowrap;
  }
  
  .status-badge.booked,
  .status-badge.confirmed {
    background: #dcfce7;
    color: #15803d;
  }
  
  .status-badge.cancelled {
    background: #fee2e2;
    color: #b91c1c;
  }
  
  .status-badge.completed {
    background: #f3e8ff;
    color: #7e22ce;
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
  
  .status-badge.unknown {
    background: #f3f4f6;
    color: #4b5563;
  }
  
  .payment-badge.paid {
    background: #dcfce7;
    color: #15803d;
  }
  
  .payment-badge.pending {
    background: #fef3c7;
    color: #92400e;
  }
  
  .payment-badge.failed {
    background: #fee2e2;
    color: #b91c1c;
  }
  
  .payment-badge.refunded {
    background: #e0e7ff;
    color: #3730a3;
  }
  
  .payment-badge.unknown {
    background: #f3f4f6;
    color: #4b5563;
  }
  
  
  /* Statistics */
  .stats-grid {
    display: grid;
    grid-template-columns: repeat(4, minmax(0, 1fr));
    gap: 17px;
    margin-bottom: 25px;
  }
  
  .stat-card {
    display: flex;
    align-items: center;
    gap: 14px;
    min-width: 0;
    padding: 20px;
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
    width: 45px;
    height: 45px;
    border-radius: 11px;
    font-size: 19px;
  }
  
  .users-icon {
    background: #eff6ff;
    color: #2563eb;
  }
  
  .participants-icon {
    background: #f3e8ff;
    color: #9333ea;
  }
  
  .active-icon {
    background: #dcfce7;
    color: #15803d;
  }
  
  .cancelled-icon {
    background: #fee2e2;
    color: #dc2626;
  }
  
  .stat-card h2 {
    margin: 0;
    color: #111827;
    font-size: 25px;
    font-weight: 750;
  }
  
  .stat-card p {
    margin: 5px 0 0;
    color: #6b7280;
    font-size: 12px;
  }
  
  
  /* Participant List */
  .list-card {
    padding: 24px;
    border: 1px solid #e5e7eb;
    border-radius: 15px;
    background: #fff;
    box-shadow: 0 5px 18px rgba(15, 23, 42, 0.04);
  }
  
  .section-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    flex-wrap: wrap;
    gap: 14px;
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
    font-size: 12px;
  }
  
  
  /* Search and Filter */
  .filter-bar {
    display: flex;
    align-items: center;
    flex-wrap: wrap;
    gap: 11px;
    margin-bottom: 20px;
  }
  
  .search-box {
    display: flex;
    align-items: center;
    flex: 1;
    min-width: 230px;
    gap: 10px;
    padding: 0 13px;
    border: 1px solid #d1d5db;
    border-radius: 9px;
    background: #fff;
    color: #9ca3af;
  }
  
  .search-box:focus-within {
    border-color: #22c55e;
    box-shadow: 0 0 0 3px rgba(34, 197, 94, 0.1);
  }
  
  .search-box input {
    width: 100%;
    min-height: 43px;
    border: none;
    outline: none;
    background: transparent;
    color: #111827;
    font: inherit;
    font-size: 12px;
  }
  
  .status-filter {
    min-height: 45px;
    padding: 9px 12px;
    border: 1px solid #d1d5db;
    border-radius: 9px;
    background: #fff;
    color: #374151;
    font: inherit;
    font-size: 12px;
  }
  
  
  /* Participants Table */
  .table-wrapper {
    width: 100%;
    overflow-x: auto;
  }
  
  .participants-table {
    width: 100%;
    min-width: 1050px;
    border-collapse: collapse;
    text-align: left;
  }
  
  .participants-table thead {
    background: #f9fafb;
  }
  
  .participants-table th {
    padding: 14px 12px;
    border-bottom: 1px solid #e5e7eb;
    color: #6b7280;
    font-size: 10px;
    font-weight: 750;
    letter-spacing: 0.5px;
    text-transform: uppercase;
    white-space: nowrap;
  }
  
  .participants-table td {
    padding: 14px 12px;
    border-bottom: 1px solid #f1f5f9;
    color: #374151;
    font-size: 12px;
    vertical-align: middle;
  }
  
  .participants-table tbody tr:hover {
    background: #fafafa;
  }
  
  .booking-id {
    display: block;
    color: #111827;
    font-size: 13px;
  }
  
  .booking-user-id {
    display: block;
    margin-top: 4px;
    color: #9ca3af;
    font-size: 10px;
  }
  
  
  /* User Details */
  .user-cell {
    display: flex;
    align-items: center;
    gap: 9px;
  }
  
  .user-avatar {
    display: flex;
    align-items: center;
    justify-content: center;
    flex-shrink: 0;
    width: 35px;
    height: 35px;
    border-radius: 50%;
    background: #dcfce7;
    color: #15803d;
    font-size: 13px;
    font-weight: 750;
  }
  
  .username {
    color: #111827;
    font-size: 12px;
  }
  
  .inactive-user {
    display: block;
    margin-top: 4px;
    color: #b91c1c;
    font-size: 10px;
  }
  
  .email-text {
    display: block;
    white-space: nowrap;
    color: #374151;
  }
  
  .phone-text {
    display: block;
    margin-top: 5px;
    color: #9ca3af;
    font-size: 10px;
  }
  
  .person-count {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    color: #374151;
    font-weight: 650;
  }
  
  
  /* Cancellation Action */
  .cancel-registration-button {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    gap: 6px;
    padding: 7px 9px;
    border: 1px solid #fecaca;
    border-radius: 7px;
    background: #fff;
    color: #b91c1c;
    font-size: 10px;
    font-weight: 650;
    cursor: pointer;
    white-space: nowrap;
  }
  
  .cancel-registration-button:hover:not(:disabled) {
    background: #fef2f2;
  }
  
  .history-label,
  .locked-label {
    display: inline-flex;
    align-items: center;
    gap: 5px;
    color: #9ca3af;
    font-size: 10px;
    white-space: nowrap;
  }
  
  
  /* Pagination */
  .pagination-section {
    display: flex;
    justify-content: space-between;
    align-items: center;
    flex-wrap: wrap;
    gap: 15px;
    margin-top: 20px;
    padding-top: 17px;
    border-top: 1px solid #e5e7eb;
  }
  
  .pagination-section p {
    margin: 0;
    color: #6b7280;
    font-size: 11px;
  }
  
  .pagination-controls {
    display: flex;
    align-items: center;
    gap: 11px;
  }
  
  .page-number {
    color: #6b7280;
    font-size: 11px;
    white-space: nowrap;
  }
  
  
  /* Information Note */
  .history-note {
    display: flex;
    align-items: flex-start;
    gap: 10px;
    margin-top: 18px;
    padding: 13px 15px;
    border: 1px solid #d1fae5;
    border-radius: 9px;
    background: #f0fdf4;
    color: #166534;
    font-size: 11px;
    line-height: 1.5;
  }
  
  .history-note i {
    flex-shrink: 0;
    font-size: 16px;
  }
  
  
  /* Loading and Empty States */
  .loading-state,
  .empty-state,
  .empty-card {
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    min-height: 210px;
    padding: 28px;
    color: #9ca3af;
    text-align: center;
  }
  
  .empty-card {
    border: 1px dashed #d1d5db;
    border-radius: 13px;
    background: #fff;
  }
  
  .loading-state > i,
  .empty-state > i,
  .empty-card > i {
    margin-bottom: 12px;
    font-size: 32px;
  }
  
  .empty-state h3,
  .empty-card h3 {
    margin: 0;
    color: #374151;
    font-size: 15px;
  }
  
  .empty-state p,
  .empty-card p,
  .loading-state p {
    max-width: 430px;
    margin: 7px 0 0;
    font-size: 12px;
    line-height: 1.5;
  }
  
  .loading-icon {
    animation: spin 1s linear infinite;
  }
  
  @keyframes spin {
    to {
      transform: rotate(360deg);
    }
  }
  
  
  /* Responsive */
  @media (max-width: 1050px) {
    .stats-grid {
      grid-template-columns: repeat(2, minmax(0, 1fr));
    }
  }
  
  @media (max-width: 650px) {
    .participants-page {
      padding: 18px;
    }
  
    .page-header h1 {
      font-size: 24px;
    }
  
    .stats-grid {
      grid-template-columns: 1fr;
      gap: 12px;
    }
  
    .trek-selector-card,
    .list-card {
      padding: 17px;
    }
  
    .filter-bar {
      align-items: stretch;
    }
  
    .search-box {
      flex-basis: 100%;
    }
  
    .status-filter,
    .search-button,
    .clear-button {
      flex: 1;
    }
  
    .pagination-section {
      align-items: flex-start;
      flex-direction: column;
    }
  
    .pagination-controls {
      width: 100%;
      justify-content: space-between;
    }
  }
  </style>